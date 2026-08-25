import os

from dotenv import load_dotenv


load_dotenv()


GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

WORKSPACE_DIR = os.getenv(
    "DEVMIND_WORKSPACE",
    "workspace",
)

MAX_RETRIES = int(
    os.getenv(
        "DEVMIND_MAX_RETRIES",
        "3",
    )
)


if not GEMINI_API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. "
        "Add it to your .env file."
    )