import uuid
from pathlib import Path
from .config import OUT_ROOT
from .state import ReelState

def ensure_run_dir(state: ReelState) -> Path:
    if "workdir" not in state:
        run_id = uuid.uuid4().hex[:8]
        state["workdir"] = str(OUT_ROOT / f"reel_{run_id}")
    p = Path(state["workdir"])
    p.mkdir(parents=True, exist_ok=True)
    return p

def seconds(x: float) -> float:
    
    return max(0.05, float(x))
