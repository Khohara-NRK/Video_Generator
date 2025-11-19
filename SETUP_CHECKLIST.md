# Setup Checklist

Use this checklist to ensure your environment is properly set up for the video generator.

## Prerequisites

- [ ] **uv** installed (version 0.9.7 or later)
  - Check: `uv --version`
  - Install: `curl -LsSf https://astral.sh/uv/install.sh | sh`

- [ ] **Python** 3.11 or higher installed
  - Check: `python --version` or `python3 --version`
  - Required: Python 3.11+ (for numpy 2.3.0+ compatibility)

- [ ] **FFmpeg** installed and in PATH
  - Check: `ffmpeg -version`
  - Install Linux: `sudo apt-get install ffmpeg`
  - Install macOS: `brew install ffmpeg`
  - Install Windows: Download from [FFmpeg website](https://ffmpeg.org/download.html)

## API Keys

- [ ] **Groq API Key** obtained
  - Sign up: [Groq Console](https://console.groq.com/)
  - Get API key from dashboard
  - Add to `.env` file

- [ ] **HuggingFace API Key** obtained
  - Sign up: [HuggingFace](https://huggingface.co/)
  - Get API key from Settings → Access Tokens
  - Add to `.env` file

- [ ] **OpenAI API Key** obtained (optional but recommended)
  - Sign up: [OpenAI](https://openai.com/)
  - Get API key from dashboard
  - Add to `.env` file

- [ ] **Brave Search API Key** obtained (optional)
  - Sign up: [Brave Search API](https://brave.com/search/api/)
  - Get API key from dashboard
  - Add to `.env` file

## Project Setup

- [ ] Navigate to project directory
  ```bash
  cd video_generator
  ```

- [ ] Create `.env` file
  ```bash
  # Copy example (if exists) or create manually
  cp .env.example .env  # or create .env manually
  ```

- [ ] Add API keys to `.env` file
  ```bash
  GROQ_API_KEY=your_groq_api_key_here
  HUGGINGFACE_API_KEY=your_huggingface_api_key_here
  OPENAI_API_KEY=your_openai_api_key_here  # Optional
  BRAVE_API_KEY=your_brave_api_key_here    # Optional
  ```

- [ ] Install dependencies using uv
  ```bash
  uv sync
  ```
  This should:
  - Create `.venv/` directory
  - Install all dependencies
  - Create `uv.lock` file

## Verification

- [ ] Verify uv installation
  ```bash
  uv --version
  ```
  Expected: Version 0.9.7 or later

- [ ] Verify virtual environment created
  ```bash
  ls -la .venv/
  ```
  Expected: `.venv/` directory exists

- [ ] Verify FFmpeg installation
  ```bash
  ffmpeg -version
  ```
  Expected: FFmpeg version information

- [ ] Verify Python packages installed
  ```bash
  source .venv/bin/activate  # Linux/macOS
  # or
  .venv\Scripts\activate     # Windows
  
  python -c "import openai, agents, moviepy; print(' All packages installed')"
  ```
  Expected: " All packages installed"

- [ ] Verify API keys loaded
  ```bash
  python -c "from config import GROQ_API_KEY, HUGGINGFACE_API_KEY; print(' API keys loaded')"
  ```
  Expected: " API keys loaded"

## Test Run

- [ ] Run a test video generation
  ```bash
  uv run python main.py "tech niche"
  ```
  Or:
  ```bash
  source .venv/bin/activate
  python main.py "tech niche"
  ```

- [ ] Verify output files created
  ```bash
  ls -la output/videos/
  ```
  Expected: Video file should be created

## Troubleshooting

If any step fails:

1. **uv sync fails**:
   - Check Python version: `python --version`
   - Check internet connection
   - Try: `uv sync --verbose`

2. **FFmpeg not found**:
   - Verify FFmpeg is installed
   - Check PATH: `echo $PATH`
   - Reinstall FFmpeg if needed

3. **API key errors**:
   - Verify API keys in `.env` file
   - Check API key permissions
   - Verify API keys are not expired

4. **Import errors**:
   - Activate virtual environment: `source .venv/bin/activate`
   - Reinstall dependencies: `uv sync`
   - Check Python version compatibility

5. **Virtual environment issues**:
   - Remove `.venv/`: `rm -rf .venv/`
   - Recreate: `uv sync`

## Next Steps

Once all checks are complete:

1. Read [QUICKSTART.md](QUICKSTART.md) for usage examples
2. Read [UV_SETUP.md](UV_SETUP.md) for uv-specific documentation
3. Read [ARCHITECTURE.md](ARCHITECTURE.md) for system architecture
4. Start generating videos!

## Quick Reference

```bash
# Setup
cd video_generator
uv sync
cp .env.example .env  # Add API keys

# Run
uv run python main.py "tech niche"

# Or activate venv
source .venv/bin/activate
python main.py "tech niche"
```

## Support

If you encounter issues:
1. Check [ENV_SETUP.md](ENV_SETUP.md) for detailed setup instructions
2. Check [UV_SETUP.md](UV_SETUP.md) for uv-specific issues
3. Check [README.md](README.md) for general documentation
4. Review error messages and troubleshoot accordingly

