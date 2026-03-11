import json
import re

import httpx

from app.config import HF_TOKEN, MODEL_ID, SYSTEM_PROMPT, LLM_MAX_TOKENS, LLM_TEMPERATURE, LLM_API_URL


class ExtractionService:
    def extract_from_transcript(self, transcript: str, form_schema: str) -> dict | None:
        response_text = self._call_huggingface_api(transcript, form_schema)
        return self._extract_json(response_text)

    def _call_huggingface_api(self, text: str, form_schema: str) -> str:
        if not HF_TOKEN:
            return "Extraction failed: Missing API Key."

        user_content = (
            f"Vă rugăm să extrageți informațiile din textul următor pe baza schemei JSON furnizate.\n\n"
            f'TEXT TRANSCRIS:\n"{text}"\n\n'
            f"SCHEMA JSON (cheile sunt numele câmpurilor, valorile sunt descrieri):\n{form_schema}\n\n"
            f"INSTRUCȚIUNI CRITICE:\n"
            f"1. Căutați în text variații ale numelor câmpurilor (ignorați diferențe de majuscule/minuscule)\n"
            f"2. Extrageți DOAR textul care apare DUPĂ numele câmpului, FĂRĂ a include numele câmpului\n"
            f"3. Extrageți tot textul care apare după numele câmpului până la următorul câmp\n"
            f"4. Păstrați textul exact așa cum apare\n"
            f'5. Dacă un câmp nu este găsit în text, folosiți "null"\n\n'
            f"JSON OUTPUT (doar JSON, fără text suplimentar):\n"
        )

        payload = {
            "model": MODEL_ID,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
            "max_tokens": LLM_MAX_TOKENS,
            "temperature": LLM_TEMPERATURE,
        }

        try:
            with httpx.Client() as client:
                response = client.post(
                    LLM_API_URL,
                    headers={
                        "Authorization": f"Bearer {HF_TOKEN}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=30.0,
                )
                response.raise_for_status()
                result = response.json()
                return result["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Extraction failed due to API error: {e}"

    @staticmethod
    def _extract_json(response_text: str) -> dict | None:
        if not response_text:
            return None
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", response_text, re.DOTALL)
            if match:
                try:
                    return json.loads(match.group())
                except json.JSONDecodeError:
                    return None
            return None

    @staticmethod
    def clean_parsed_result(parsed_json: dict, target_fields: list[str]) -> dict:
        if parsed_json is None:
            return {field: "" for field in target_fields}

        result = {}
        for field in target_fields:
            value = parsed_json.get(field)

            if value is None or value == "null":
                result[field] = ""
            elif isinstance(value, list):
                result[field] = ", ".join(str(item) for item in value)
            elif isinstance(value, dict):
                result[field] = str(value)
            else:
                result[field] = ExtractionService._strip_field_prefix(field, str(value))

        return result

    @staticmethod
    def _strip_field_prefix(field: str, value: str) -> str:
        field_lower = field.lower()
        value_lower = value.lower()

        if value_lower.startswith(field_lower):
            remaining = value[len(field):].strip()
            remaining = remaining.lstrip(",").lstrip(":").strip()
            return remaining

        variations = [
            field.replace("ul ", " ").replace("ului ", " "),
            field.replace("ul ", "").replace("ului ", ""),
            field.split()[-1] if len(field.split()) > 1 else field,
        ]
        for variation in variations:
            if value_lower.startswith(variation.lower()):
                remaining = value[len(variation):].strip()
                remaining = remaining.lstrip(",").lstrip(":").strip()
                return remaining

        return value


extraction_service = ExtractionService()
