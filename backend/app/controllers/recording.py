import json

from fastapi import APIRouter, UploadFile, File, HTTPException, Form

from app.schemas.recording import ProcessRecordingResponse
from app.config import FORM_SCHEMAS
from app.services.transcription_service import transcription_service
from app.services.extraction_service import extraction_service
from app.utils.encoding import safe_print, extract_exception_info

router = APIRouter()


@router.post("/process-recording", response_model=ProcessRecordingResponse)
async def process_recording_endpoint(
    audio_file: UploadFile = File(...),
    fields_json: str = Form(...),
    form_type: str = Form(None),
):
    target_fields = _parse_fields(fields_json)
    audio_content = await audio_file.read()

    safe_print(f"Processing audio file: {audio_file.filename}, size: {len(audio_content)} bytes")
    safe_print(f"Content type: {audio_file.content_type}, Form type: {form_type}")

    try:
        raw_transcript = transcription_service.transcribe(audio_content, audio_file.content_type)
        safe_print(f"Transcription successful, length: {len(raw_transcript)} chars")

        form_schema = _build_schema(target_fields, form_type)
        form_schema_str = json.dumps(form_schema, indent=2, ensure_ascii=False)

        parsed_json = extraction_service.extract_from_transcript(raw_transcript, form_schema_str)
        cleaned = extraction_service.clean_parsed_result(parsed_json, target_fields)

        return ProcessRecordingResponse(raw_transcript=raw_transcript, parsed_json=cleaned)

    except RuntimeError as e:
        _handle_runtime_error(e)
    except Exception as e:
        _handle_unexpected_error(e)


def _parse_fields(fields_json: str) -> list[str]:
    try:
        fields_data = json.loads(fields_json)
        target_fields = fields_data.get("fields", [])
        if not target_fields or not isinstance(target_fields, list):
            raise HTTPException(status_code=400, detail="Invalid 'fields' array provided.")
        return target_fields
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="'fields_json' must be a valid JSON string.")


def _build_schema(target_fields: list[str], form_type: str | None) -> dict:
    if form_type and form_type in FORM_SCHEMAS:
        predefined = FORM_SCHEMAS[form_type]
        return {
            field: predefined.get(field, f"valoarea pentru {field}")
            for field in target_fields
        }
    return {field: f"dimensiunea in mm pentru {field}" for field in target_fields}


def _handle_runtime_error(e: RuntimeError):
    if hasattr(e, "args") and e.args and isinstance(e.args[0], str):
        error_msg = e.args[0]
        safe_print(f"Processing failed: {error_msg}")
        raise HTTPException(status_code=500, detail=error_msg)
    error_type, error_msg = extract_exception_info(e)
    safe_print(f"Processing failed: {error_type}")
    raise HTTPException(status_code=500, detail=error_msg)


def _handle_unexpected_error(e: Exception):
    error_type, error_msg = extract_exception_info(e)
    safe_print(f"Unexpected error: {error_type}")
    raise HTTPException(status_code=500, detail=f"Unexpected error: {error_msg}")
