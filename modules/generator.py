import shutil
from pathlib import Path

FIX = Path(__file__).parents[1] / "tests/fixtures"
EXT = {"image": "png", "motion": "mp4", "voice": "wav", "sfx": "wav"}

def generate(element: dict, out_dir: str) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    ext = EXT[element["type"]]
    stem = f"{element['id']}_v{element['version']}"
    shutil.copy(FIX / f"test.{ext}", out / f"{stem}.{ext}")
    if element["type"] == "motion":
        shutil.copy(FIX / "test.png", out / f"{stem}.png")
    return {"id": element["id"], "status": "done",
            "path": f"assets/{stem}.{ext}", "error": None}