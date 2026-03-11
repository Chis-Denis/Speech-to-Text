from deepgram import DeepgramClient

from app.config import (
    DEEPGRAM_API_KEY,
    TRANSCRIPTION_MODEL,
    TRANSCRIPTION_LANGUAGE,
    TRANSCRIPTION_SMART_FORMAT,
    MIN_TRANSCRIPT_LENGTH,
    MAX_GENERIC_PHRASE_LENGTH,
    GENERIC_PHRASES,
)
from app.utils.encoding import safe_print, extract_exception_info


class TranscriptionService:
    def __init__(self):
        self._client = None

    def _get_client(self):
        if self._client is None:
            if not DEEPGRAM_API_KEY:
                raise RuntimeError("DEEPGRAM_API_KEY is not set in environment variables.")
            try:
                self._client = DeepgramClient(api_key=DEEPGRAM_API_KEY)
            except Exception as init_error:
                error_type, error_msg = extract_exception_info(init_error)
                safe_print(f"[ERROR] Failed to initialize DeepgramClient: {error_type}")
                raise RuntimeError(f"Failed to initialize Deepgram client: {error_msg}")
        return self._client

    def transcribe(self, audio_content: bytes, content_type: str) -> str:
        client = self._get_client()

        try:
            safe_print("Calling Deepgram API...")
            response = client.listen.v1.media.transcribe_file(
                request=audio_content,
                smart_format=TRANSCRIPTION_SMART_FORMAT,
                model=TRANSCRIPTION_MODEL,
                language=TRANSCRIPTION_LANGUAGE,
            )

            try:
                transcript_text = response.results.channels[0].alternatives[0].transcript
            except (AttributeError, IndexError, KeyError):
                raise RuntimeError(
                    "Nu s-a putut extrage transcrierea din răspunsul API. Vă rugăm să încercați din nou."
                )

            if transcript_text is None:
                raise RuntimeError(
                    "Nu s-a detectat niciun vorbire în înregistrare. Vă rugăm să înregistrați din nou."
                )

            transcript_text = str(transcript_text).strip()
            self._validate_transcript(transcript_text)

            safe_print(f"Transcript validated successfully: {len(transcript_text)} characters")
            return transcript_text

        except RuntimeError:
            raise
        except Exception as e:
            error_type, error_msg = extract_exception_info(e)
            safe_print(f"Deepgram API Error - Type: {error_type}")
            raise RuntimeError(f"Transcription error: {error_msg}")

    def _validate_transcript(self, text: str):
        if not text:
            raise RuntimeError(
                "Nu s-a detectat niciun vorbire în înregistrare. Vă rugăm să înregistrați din nou."
            )

        text_lower = text.lower()
        is_generic = any(phrase in text_lower for phrase in GENERIC_PHRASES)
        if is_generic and len(text) < MAX_GENERIC_PHRASE_LENGTH:
            raise RuntimeError(
                "Vorbirea nu a putut fi recunoscută clar sau înregistrarea conține doar zgomot. "
                "Vă rugăm să vorbiți clar și să înregistrați din nou."
            )

        if len(text) < MIN_TRANSCRIPT_LENGTH:
            raise RuntimeError(
                "Înregistrarea este prea scurtă sau neclară. Vă rugăm să înregistrați din nou."
            )


transcription_service = TranscriptionService()
