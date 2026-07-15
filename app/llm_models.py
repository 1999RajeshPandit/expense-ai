import os
from langchain_groq import ChatGroq

from app.config import load_environment

load_environment()

# Models
# MODEL_LLAMA="llama-3.1-8b-instant"
# MODEL_META_LLAMA="meta-llama/llama-4-scout-17b-16e-instruct"
# MODEL_OPEN_AI="openai/gpt-oss-120b"

__TEMPERATURE = 0.2
__MAX_TOKEN = 5000
__TIMEOUT = 30

# Read env variable
llama_model_name = os.getenv("MODEL_LLAMA")
meta_model_name = os.getenv("MODEL_META_LLAMA")
open_ai_model_name = os.getenv("MODEL_OPEN_AI")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Create model
LLAMA_MODEL = ChatGroq(
    # model="llama-3.3-70b-versatile",
    model=llama_model_name,
    temperature=__TEMPERATURE,
    max_tokens=__MAX_TOKEN,
    timeout=__TIMEOUT,
    api_key=GROQ_API_KEY
)

META_MODEL = ChatGroq(
    model=meta_model_name,
    temperature=__TEMPERATURE,
    max_tokens=__MAX_TOKEN,
    timeout=__TIMEOUT,
    api_key=GROQ_API_KEY
)

OPEN_AI_MODEL = ChatGroq(
    model=open_ai_model_name,
    temperature=__TEMPERATURE,
    max_tokens=__MAX_TOKEN,
    timeout=__TIMEOUT,
    api_key=GROQ_API_KEY,
    # thinking={"type": "enabled", "budget_tokens": 5000},
)
