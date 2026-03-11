import os

import yaml
from dotenv import load_dotenv

load_dotenv()

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "config.yaml")

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    _yaml = yaml.safe_load(f)

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY", "")
HF_TOKEN = os.getenv("HF_TOKEN", "")
APP_TITLE = _yaml["app"]["title"]
APP_VERSION = _yaml["app"]["version"]

CORS_ORIGINS = _yaml["cors"]["origins"]

SESSION_TIMEOUT_HOURS = _yaml["auth"]["session_timeout_hours"]
MIN_PASSWORD_LENGTH = _yaml["auth"]["min_password_length"]
HASH_SCHEME = _yaml["auth"]["hash_scheme"]

MODEL_ID = _yaml["llm"]["model_id"]
LLM_MAX_TOKENS = _yaml["llm"]["max_tokens"]
LLM_TEMPERATURE = _yaml["llm"]["temperature"]
LLM_API_URL = _yaml["llm"]["api_url"]
SYSTEM_PROMPT = _yaml["llm"]["system_prompt"]

TRANSCRIPTION_MODEL = _yaml["transcription"]["model"]
TRANSCRIPTION_LANGUAGE = _yaml["transcription"]["language"]
TRANSCRIPTION_SMART_FORMAT = _yaml["transcription"]["smart_format"]
MIN_TRANSCRIPT_LENGTH = _yaml["transcription"]["min_transcript_length"]
MAX_GENERIC_PHRASE_LENGTH = _yaml["transcription"]["max_generic_phrase_length"]
GENERIC_PHRASES = _yaml["transcription"]["generic_phrases"]

FORM_SCHEMAS = _yaml["form_schemas"]
