import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# OpenAI client
client = OpenAI()

# Output root
OUT_ROOT = Path("out")
OUT_ROOT.mkdir(parents=True, exist_ok=True)
