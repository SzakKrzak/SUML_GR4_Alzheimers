from pathlib import Path
import subprocess
import sys


root = Path(__file__).resolve().parent.parent
backend = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "backend.app.main:app", "--reload"],
    cwd=root,
)

try:
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", str(root / "frontend" / "app.py")],
        cwd=root,
        check=True,
    )
finally:
    if backend.poll() is None:
        backend.terminate()
        backend.wait()
