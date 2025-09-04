from ..config import client
from ..state import ReelState
from ..utils import ensure_run_dir

def audio_agent(state: ReelState) -> dict:
    """Agent 2: Generate a single narration track via gpt-4o-mini-tts."""
    script = state["script"]
    scenes = script.get("scenes", [])
    narration = " ".join(s.get("narration", "") for s in scenes).strip()
    if not narration:
        narration = "This is a short reel."

    run_dir = ensure_run_dir(state)
    out_path = run_dir / "narration.mp3"

    with client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=narration,
        response_format="mp3",
    ) as stream:
        stream.stream_to_file(str(out_path))

    return {"audio_path": str(out_path)}
