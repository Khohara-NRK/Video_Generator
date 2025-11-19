import os
from dotenv import load_dotenv

load_dotenv(override=True)

# --- API Keys ---
BRAVE_API_KEY = os.getenv("BRAVE_API_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
HF_TOKEN = os.getenv("HF_TOKEN", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# --- API URLs ---
BRAVE_API_URL = "https://api.search.brave.com/res/v1/web/search"
HF_MODEL = "black-forest-labs/FLUX.1-schnell"
HF_API_URL = f"https://router.huggingface.co/hf-inference/models/{HF_MODEL}"
POLLINATIONS_API_URL = "https://image.pollinations.ai/prompt"
OPENAI_IMAGE_MODEL = "dall-e-3"
OPENAI_IMAGE_SIZE = "1024x1024"
USE_POLLINATIONS = True
USE_OPENAI = False

# --- Groq model ---
GROQ_MODEL = "openai/gpt-oss-120b"

# --- Folders ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
IMAGES_DIR = os.path.join(OUTPUT_DIR, "images")
AUDIO_DIR = os.path.join(OUTPUT_DIR, "audio")
ANIMATIONS_DIR = os.path.join(OUTPUT_DIR, "animations")
VIDEOS_DIR = os.path.join(OUTPUT_DIR, "videos")

for d in [OUTPUT_DIR, IMAGES_DIR, AUDIO_DIR, ANIMATIONS_DIR, VIDEOS_DIR]:
    os.makedirs(d, exist_ok=True)

# --- Video settings ---
SEGMENTS_COUNT = 6
VIDEO_DURATION_SECONDS = 30
SEGMENT_DURATION = VIDEO_DURATION_SECONDS / SEGMENTS_COUNT
