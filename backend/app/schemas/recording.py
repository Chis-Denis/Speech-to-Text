from typing import Dict, Any

from pydantic import BaseModel


class ProcessRecordingRequest(BaseModel):
    fields: list[str]


class ProcessRecordingResponse(BaseModel):
    raw_transcript: str
    parsed_json: Dict[str, Any]
