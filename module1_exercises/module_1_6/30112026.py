import requests
from pathlib import Path

CURRENT_DIR = Path(__file__).parent

print(CURRENT_DIR)

IMAGES_DIR = CURRENT_DIR / "images"
IMAGES_DIR.mkdir(exist_ok=True, parents=True)