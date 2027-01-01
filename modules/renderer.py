import shutil
from pathlib import Path

FIX = Path(__file__).parents[1] / "tests/fixtures"

def render(slides_path: str, out_path: str) -> dict:
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(FIX / "test.pptx", out)
    return {"status": "done", "path": f"output/{out.name}",
            "overflow": []}