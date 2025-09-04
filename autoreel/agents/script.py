import json
from ..config import client
from ..state import ReelState

def script_agent(state: ReelState) -> dict:
    """Agent 1: Create fixed JSON script via GPT-4o-mini (reasoning)."""
    user_input = state.get("user_input", "Make a reel about why cats land on their feet")
    sys = (
        "You generate a strict JSON object for a 60s reel.\n"
        "Fields:\n"
        "- reel_title: string\n"
        "- duration: number (seconds, ~60)\n"
        "- scenes: array of objects [{id,start,end,narration,image_prompt,animation:{entrance,exit}}]\n"
        "Constraints:\n"
        "- start/end are seconds; end > start; sum covers ~0..duration\n"
        "- narration is concise and engaging\n"
        "- image_prompt is a clear prompt for an image generator\n"
        "- animation.entrance and animation.exit ∈ {fade_in, fade_out}\n"
        "Return ONLY JSON. No markdown or text."
    )
    user = f"Topic: {user_input}\nReturn JSON now."

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": sys},
            {"role": "user", "content": user},
        ],
    )
    content = resp.choices[0].message.content
    try:
        script = json.loads(content)
    except Exception:
        script = {
            "reel_title": "Untitled Reel",
            "duration": 60,
            "scenes": [
                {
                    "id": 1, "start": 0, "end": 7,
                    "narration": "Welcome to this quick reel!",
                    "image_prompt": "An abstract intro background",
                    "animation": {"entrance": "fade_in", "exit": "fade_out"}
                }
            ]
        }
    return {"script": script}
