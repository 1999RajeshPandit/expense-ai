import os
from pathlib import Path

from dotenv import load_dotenv


def load_environment() -> None:
    """Load project environment variables and configure LangSmith tracing."""
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(env_path, override=False)

    def _set_if_missing(name: str, value: str) -> None:
        if not os.getenv(name):
            os.environ[name] = value

    tracing_enabled = str(os.getenv("LANGSMITH_TRACING", "true")).strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }
    tracing_value = "true" if tracing_enabled else "false"

    _set_if_missing("LANGSMITH_TRACING", tracing_value)
    _set_if_missing("LANGCHAIN_TRACING_V2", tracing_value)
    _set_if_missing("LANGSMITH_ENDPOINT", "https://api.smith.langchain.com")
    _set_if_missing("LANGCHAIN_ENDPOINT", os.environ["LANGSMITH_ENDPOINT"])

    smith_api_key = os.getenv("LANGSMITH_API_KEY") or os.getenv("LANGCHAIN_API_KEY") or ""
    _set_if_missing("LANGSMITH_API_KEY", smith_api_key)
    _set_if_missing("LANGCHAIN_API_KEY", os.environ["LANGSMITH_API_KEY"])

    project_name = (
        os.getenv("LANGSMITH_PROJECT")
        or os.getenv("LANGCHAIN_PROJECT")
        or os.getenv("PROJECT_NAME")
        or "expense-ai"
    )
    _set_if_missing("LANGSMITH_PROJECT", project_name)
    _set_if_missing("LANGCHAIN_PROJECT", os.environ["LANGSMITH_PROJECT"])
