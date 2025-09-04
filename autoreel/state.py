from typing import TypedDict, List, Dict, Any

class ReelState(TypedDict, total=False):
    user_input: str
    plan: List[Any]
    script: Dict[str, Any]
    audio_path: str
    images: List[str]
    video_path: str
    workdir: str
