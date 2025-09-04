import base64
from ..config import client
from ..state import ReelState
from ..utils import ensure_run_dir

def image_agent(state: ReelState) -> dict:
    """Agent 3: Generate one image per scene via DALL·E 3."""
    run_dir = ensure_run_dir(state)
    script = state["script"]
    scenes = script.get("scenes", [])
    paths = []

    for i, sc in enumerate(scenes, start=1):
        prompt = sc.get("image_prompt", "Cinematic background")
        img = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1792",
            n=1,
            response_format="b64_json"
        )
        b64 = img.data[0].b64_json
        data = base64.b64decode(b64)
        p = run_dir / f"scene_{i:02d}.png"
        with open(p, "wb") as f:
            f.write(data)
        paths.append(str(p))

    return {"images": paths}
