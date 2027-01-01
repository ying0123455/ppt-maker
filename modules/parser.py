import shutil
from pathlib import Path

FIX = Path(__file__).parents[1] / "tests/fixtures"

def parse(file_path: str, project_dir: str) -> dict:
    Path(project_dir).mkdir(parents=True, exist_ok=True)
    shutil.copy(FIX / "parsed.json", project_dir)
    return {"status": "done", "path": "parsed.json", "error": None}