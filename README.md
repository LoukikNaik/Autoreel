## Autoreel - Multi Agent Reel Generator

Generate a 1‑minute reel using a LangGraph multi‑agent pipeline:
script → TTS audio → images → final video.

### Background

Autoreel orchestrates a small set of focused agents using LangGraph to turn a single user prompt into a finished vertical reel.

- **Supervisor agent**: Initializes a working directory and defines the deterministic plan: `script → (audio || images) → video`.
- **Script agent**: Expands the prompt into a structured script with time-coded scenes, narration, and optional simple animations.
- **Audio agent**: Converts the narration into an MP3 track using OpenAI TTS.
- **Images agent**: Generates one scene background per script scene using OpenAI image generation.
- **Video agent**: Composes the images and audio into a single MP4 using MoviePy (with optional fades).

Under the hood:
- **LangGraph** manages state between nodes (agents). Each agent returns partial updates which are merged into a shared state.
- **OpenAI** is used for script generation (via the LLM), TTS (audio), and image generation.
- **MoviePy + ffmpeg** render the final video.
- Outputs for a run are written under a single `out/<run>/` directory controlled by `state["workdir"]`.

### Prerequisites
- Python 3.9+
- ffmpeg (required by moviepy)
  - macOS: `brew install ffmpeg`
  - Linux (Debian/Ubuntu): `sudo apt-get update && sudo apt-get install -y ffmpeg`
  - Windows: install from the ffmpeg site and add to PATH
- OpenAI API key

### Setup

1) Clone and enter the project directory
```bash
git clone https://github.com/LoukikNaik/Autoreel.git
cd Autoreel
```

2) Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

3) Install the package
```bash
pip install -e .
```

4) Configure your API key (either env var or .env)
```bash
export OPENAI_API_KEY="sk-..."        # macOS/Linux
# setx OPENAI_API_KEY "sk-..."       # Windows (new shell needed)

# Alternatively, create a .env file at repo root:
# OPENAI_API_KEY=sk-...
```

### Run

The example entrypoint is `autoreel/main.py`. It builds the graph and streams progress.
By default it writes outputs under `out/reel_<id>/`.

```bash
python -m autoreel.main --user_input "Make a 1 minute reel on consistent hashing"
```


### Outputs

- Images: `out/<run>/scene_XX.png`
- Audio: `out/<run>/narration.mp3`
- Video: `out/<run>/final_reel.mp4`

### Troubleshooting

- ffmpeg not found: install ffmpeg and ensure it’s on your PATH.
- Authentication errors: verify `OPENAI_API_KEY` is set in your environment or `.env`.
- Different folders per agent: run the full graph in one execution, or specify a fixed run id as shown above so all agents share the same `workdir`.