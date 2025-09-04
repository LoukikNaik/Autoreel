from .graph.build_graph import build_graph
from .state import ReelState
from .config import OUT_ROOT
import uuid
import argparse

DEFAULT_USER_INPUT = "Make a 1 minute reel with any interesting system design concept."

def run(user_input: str | None = None, path: str = uuid.uuid4().hex[:8]):
    app = build_graph()
    prompt = user_input or DEFAULT_USER_INPUT
    initial: ReelState = {
        "user_input": prompt,
        "workdir": f"{OUT_ROOT}/{path}"
    }
    for update in app.stream(initial, stream_mode="updates"):
        node = update.get("node")
        val = update.get("value")
        print(update)
        print(f"[Node finished: {node}]")
        if val:
            print(val)
        print("-" * 50)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Autoreel pipeline")
    parser.add_argument(
        "--user_input",
        type=str,
        required=False,
        help="Prompt describing the reel to generate"
    )
    args = parser.parse_args()
    run(user_input=args.user_input)
