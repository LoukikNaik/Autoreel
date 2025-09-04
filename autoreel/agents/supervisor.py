from ..state import ReelState
from ..utils import ensure_run_dir

def supervisor_agent(state: ReelState) -> dict:
    """Deterministic plan: script → (audio || images) → video."""
    ensure_run_dir(state)
    return {"plan": ["script", ["audio", "images"], "video"]}
