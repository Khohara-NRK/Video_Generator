# Multi‑Agent Short‑Video Generator (Groq + HF + OpenAI + Pollinations)

A focused, production‑style pipeline that turns a simple niche/topic into a fully rendered ~30‑second vertical video: researched hook, 6‑segment script, AI voiceover, AI images, animations, and final MP4 – all orchestrated by cooperating agents.

This README explains:
- What the project does and how the agents work together
- Exactly what you need installed
- Which API keys are required or optional
- How to choose between the three image‑generation options (OpenAI / Hugging Face / Pollinations)
- How to run from CLI or via the Gradio UI

---

## 1. High‑Level Overview

Given a niche like “AI productivity tips” or “morning motivation”, the system:

1. **Researcher Agent** (`agents_grp/researcher.py`)  
   - Optionally calls the **Brave Search API** to pull recent trends and snippets.  
   - Falls back to a simple, generic description if no key is configured.

2. **Script Writer Agent** (`agents_grp/script_writer.py`)  
   - Uses **Groq** (OpenAI‑compatible API) to generate a tight, 6‑segment script.  
   - Each segment includes narration text and a visual description.

3. **Voiceover Agent** (`agents_grp/voiceover.py`)  
   - Uses **Groq TTS** (`playai-tts`) for high‑quality voiceover.  
   - Falls back to **gTTS** (Google Text‑to‑Speech) if Groq fails.  
   - Final fallback creates a **silent** track of the correct duration.

4. **Image Generator Agent** (`agents_grp/image_generator.py`)  
   - Generates one image per script segment using **one of three options**:  
     - **OpenAI Images (DALL·E)** – highest quality, paid, requires `OPENAI_API_KEY`.  
     - **Hugging Face Inference** – good quality, can be free or paid, requires `HF_TOKEN`.  
     - **Pollinations** – totally free, no key required, minimal setup.

5. **Animator Agent** (`agents_grp/animator.py`)  
   - Converts images into short animated clips using MoviePy.  
   - Applies simple effects and transitions.

6. **Assembler Agent** (`agents_grp/assembler.py`)  
   - Concatenates the animated clips and attaches the voiceover audio.  
   - Exports a final MP4 to `output/videos/final_video.mp4`.

The **`VideoGeneratorOrchestrator`** (`orchestrator.py`) coordinates all agents end‑to‑end.  
You can use the system via:
- **CLI** – `python main.py "your niche here"`  
- **Gradio UI** – `python -m video_generator.gradio_app` (or a launcher script)

---

## 2. Requirements

**Language & tooling**
- Python **3.11+** (required for modern dependency set, including `numpy 2.x`).
- **uv** (recommended) or **pip** for dependency management.
- **FFmpeg** installed and available on your PATH.

**System dependencies**
- FFmpeg:
  - Linux: `sudo apt-get install ffmpeg`
  - macOS: `brew install ffmpeg`
  - Windows: download from https://ffmpeg.org/download.html and add to PATH.

**Python packages**
- Managed by `pyproject.toml` and `requirements.txt` in `video_generator/`.  
  Key libraries include:
  - `moviepy` – video processing and animation
  - `pydub` – audio handling
  - `gtts` – TTS fallback
  - `openai` – used with Groq and OpenAI APIs
  - `requests`, `Pillow` – HTTP + image processing
  - `python-dotenv` – `.env` loading

---

## 3. API Keys & Environment Variables

All configuration is read from environment variables via `config.py` (which uses `dotenv`).

Create a `.env` file in `video_generator/` (or project root) and set:

```env
# Required for script + TTS (Groq)
GROQ_API_KEY=your_groq_api_key_here

# Required for Hugging Face image generation (if you use HF)
HF_TOKEN=your_huggingface_token_here

# Optional: OpenAI image generation (best quality, paid)
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Brave Search for research
BRAVE_API_KEY=your_brave_search_api_key_here
```

### Summary of keys

- `GROQ_API_KEY` (required for full experience)
  - Used by:
    - `ScriptWriterAgent` (LLM via Groq → `GROQ_MODEL`)
    - `VoiceoverAgent` (Groq TTS `playai-tts`)

- `HF_TOKEN` (required if you want to use Hugging Face for images)
  - Used by:
    - `ImageGeneratorAgent` via `HF_API_URL` in `config.py`

- `OPENAI_API_KEY` (optional but recommended for best image quality)
  - Used by:
    - `ImageGeneratorAgent` with `OPENAI_IMAGE_MODEL` (`dall-e-3` by default)

- `BRAVE_API_KEY` (optional, but makes research better)
  - Used by:
    - `ResearcherAgent` to call the Brave Search API.

If a key is missing, the corresponding agent falls back gracefully (e.g., generic research text, placeholders, gTTS, or silent audio).

---

## 4. Image Generation Modes (3 Options)

Image generation is controlled from `config.py`:

```python
HF_TOKEN = os.getenv("HF_TOKEN", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

HF_MODEL = "black-forest-labs/FLUX.1-schnell"
HF_API_URL = f"https://router.huggingface.co/hf-inference/models/{HF_MODEL}"
POLLINATIONS_API_URL = "https://image.pollinations.ai/prompt"

OPENAI_IMAGE_MODEL = "dall-e-3"
OPENAI_IMAGE_SIZE = "1024x1024"

USE_POLLINATIONS = True
USE_OPENAI = False
```

The `ImageGeneratorAgent` decides which backend to use as follows:

1. **Best Quality (OpenAI Images / DALL·E)**  
   - Set in `config.py`:
     ```python
     USE_OPENAI = True
     USE_POLLINATIONS = False
     ```
   - Requirements:
     - `OPENAI_API_KEY` set in `.env`.
   - Behavior:
     - Uses `openai.images.generate` with `OPENAI_IMAGE_MODEL` and `OPENAI_IMAGE_SIZE`.

2. **Medium Quality, Free/Flexible (Hugging Face)**  
   - The code uses Hugging Face **when both**:
     ```python
     USE_OPENAI = False
     USE_POLLINATIONS = False
     ```
   - Requirements:
     - `HF_TOKEN` set in `.env`.
   - Behavior:
     - Calls `HF_API_URL` (`black-forest-labs/FLUX.1-schnell` by default).
   - Conceptually, this is your **“USE_HF = True”** mode: if neither OpenAI nor Pollinations is turned on, Hugging Face is used by default.

3. **Totally Free & Hassle‑Free (Pollinations)**  
   - Set in `config.py`:
     ```python
     USE_OPENAI = False
     USE_POLLINATIONS = True
     ```
   - Requirements:
     - **No API key needed.**
   - Behavior:
     - Uses `POLLINATIONS_API_URL` (`https://image.pollinations.ai/prompt`) to fetch images.

If anything fails (network issue, rate limit, invalid keys), the agent automatically creates **placeholder frames** so the pipeline still completes.

---

## 5. Installing & Setting Up

From the repository root:

```bash
cd video_generator
```

### 5.1 Install dependencies (recommended: uv)

```bash
uv sync
```

This will:
- Create `.venv/`
- Install all dependencies from `pyproject.toml`
- Generate `uv.lock` for reproducible installs

**Alternative (pip):**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 5.2 Configure environment

1. Create `.env`:
   ```bash
   cp .env.example .env   # if provided
   # or create manually
   ```
2. Add your keys:
   ```env
   GROQ_API_KEY=...
   HF_TOKEN=...
   OPENAI_API_KEY=...
   BRAVE_API_KEY=...
   ```
3. Adjust `config.py`:
   - Toggle `USE_OPENAI` / `USE_POLLINATIONS` as described above.
   - You can also tweak:
     - `SEGMENTS_COUNT`
     - `VIDEO_DURATION_SECONDS`
     - Output folder paths (`OUTPUT_DIR`, `IMAGES_DIR`, `AUDIO_DIR`, `ANIMATIONS_DIR`, `VIDEOS_DIR`)

### 5.3 Quick verification

Use the included `SETUP_CHECKLIST.md`:

```bash
uv --version
ffmpeg -version
source .venv/bin/activate
python -c "from config import GROQ_API_KEY, HF_TOKEN; print('API keys loaded')"
```

---

## 6. Running the Pipeline

### 6.1 Command‑line usage

Run with a niche argument:

```bash
uv run python main.py "ai productivity tips"
```

Or, inside the virtualenv:

```bash
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python main.py "morning motivation"
```

If you omit the argument, the script will prompt you for a niche in the terminal.

### 6.2 Gradio web UI

The Gradio app (`gradio_app.py`) provides a simple web interface:

- Topic dropdown (Tech / Health / News / None)
- Custom sub‑topic text field
- **Status** area that streams all agent progress prints (research, script, images, voice, animation, assembly)
- Video preview pane for the final MP4

Run:

```bash
uv run python -m video_generator.gradio_app
```

Then open the URL printed by Gradio (usually `http://127.0.0.1:7860`).

---

## 7. Output Structure

All generated assets are stored under `video_generator/output/`:

```text
output/
├── images/        # One image per script segment
├── audio/         # Voiceover MP3
├── animations/    # Per‑segment MP4 clips
└── videos/        # Final assembled MP4 (e.g. final_video.mp4)
```

You can safely delete subfolders if you want to clear old results; they will be re‑created on the next run.

---

## 8. Agent‑Level Details (Quick Reference)

- **ResearcherAgent**
  - File: `agents_grp/researcher.py`
  - Uses Brave Search (`BRAVE_API_URL`, `BRAVE_API_KEY`)
  - Falls back to a generic description if no key is set or if the call fails.

- **ScriptWriterAgent**
  - File: `agents_grp/script_writer.py`
  - Uses Groq LLM (`GROQ_MODEL`, default `openai/gpt-oss-120b`) via `GROQ_API_KEY`
  - Produces 6 normalized segments with `narration` and `visual` fields.

- **ImageGeneratorAgent**
  - File: `agents_grp/image_generator.py`
  - Chooses between OpenAI / Pollinations / Hugging Face based on `USE_OPENAI`, `USE_POLLINATIONS`, and token presence.
  - Creates placeholder frames if all image backends fail.

- **VoiceoverAgent**
  - File: `agents_grp/voiceover.py`
  - Primary: Groq TTS (`playai-tts`) using `GROQ_API_KEY`
  - Fallback: gTTS
  - Final fallback: silent audio with duration `VIDEO_DURATION_SECONDS`

- **AnimatorAgent**
  - File: `agents_grp/animator.py`
  - Animated clips built via MoviePy with simple transitions.

- **AssemblerAgent**
  - File: `agents_grp/assembler.py`
  - Concatenates animation clips, attaches audio, exports final MP4.

---

## 9. Troubleshooting & Tips

- **FFmpeg errors**  
  - Ensure `ffmpeg` is installed and on PATH (`ffmpeg -version` should work).  
  - On Windows, add the FFmpeg `bin` folder to your PATH.

- **No video generated / empty output**  
  - Check console or Gradio status output for errors.  
  - Verify `GROQ_API_KEY` is set and valid.  
  - Make sure `output/` and its subfolders are writeable.

- **Image generation problems**  
  - For OpenAI mode: verify `OPENAI_API_KEY` and `USE_OPENAI = True`.  
  - For Hugging Face mode: verify `HF_TOKEN`, and set `USE_OPENAI = False`, `USE_POLLINATIONS = False`.  
  - For Pollinations mode: just set `USE_POLLINATIONS = True` (no key required).

- **Audio / TTS issues**  
  - If Groq TTS fails, system falls back to gTTS automatically.  
  - Ensure `pydub` and `ffmpeg` are correctly installed.

---

## 10. Why This Setup Is Impactful

This project is designed as a **practical template** for real‑world AI content pipelines:

- Shows how to **mix and match providers** (Groq, OpenAI, Hugging Face, Pollinations, Brave) behind a clean agent interface.
- Demonstrates **resilient fallbacks** – the pipeline keeps producing a video even when some services are unavailable.
- Uses clear configuration flags so you can:
  - Start completely free (Pollinations + gTTS + generic research).
  - Gradually upgrade to higher‑quality paid services as needed.
- Serves as a strong foundation to plug in:
  - Your own prompts and models,
  - Different TTS voices,
  - Additional animation styles,
  - Branding overlays, intros, and outros.

If you want to extend it (e.g., different lengths, platforms, or templates), you already have a battle‑tested, end‑to‑end structure to build on.

