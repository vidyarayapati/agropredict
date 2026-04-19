"""
Start AgroPredict: ML (8000), Backend (5000), Streamlit (8501).
Double-click or: python run_all.py

Logs: logs/ml.log, logs/api.log, logs/ui.log
"""
from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs"
ML_DIR = ROOT / "ml_model"
BE_DIR = ROOT / "backend"
FE_DIR = ROOT / "frontend"
ENV_FILE = ROOT / ".env"


def _wait_port(host: str, port: int, timeout: float = 60.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with socket.create_connection((host, port), timeout=2.0):
                return True
        except OSError:
            time.sleep(0.5)
    return False


def _pip_install(req: Path) -> None:
    if not req.is_file():
        return
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q", "-r", str(req)],
        check=False,
        cwd=str(ROOT),
    )


def _spawn(name: str, cwd: Path, args: list[str], extra_env: dict | None = None) -> subprocess.Popen:
    LOGS.mkdir(parents=True, exist_ok=True)
    log_path = LOGS / f"{name}.log"
    log_f = open(log_path, "a", encoding="utf-8", buffering=1)
    log_f.write(f"\n\n===== {time.strftime('%Y-%m-%d %H:%M:%S')} =====\n")
    log_f.flush()
    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)
    if ENV_FILE.is_file():
        env.setdefault("PYTHONUTF8", "1")
    cmd = [sys.executable, "-m", *args]
    creationflags = 0
    if sys.platform == "win32":
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP
    return subprocess.Popen(
        cmd,
        cwd=str(cwd),
        stdout=log_f,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        env=env,
        creationflags=creationflags,
        close_fds=sys.platform != "win32",
    )


def main() -> int:
    print("AgroPredict - starting services...")
    print(f"Python: {sys.executable}")
    print(f"Root:   {ROOT}")

    if not (ML_DIR / "model" / "yield_model.pkl").is_file():
        print("Training model (first run)...")
        subprocess.run(
            [sys.executable, "generate_dataset.py"],
            cwd=str(ML_DIR),
            check=False,
        )
        _pip_install(ML_DIR / "requirements.txt")
        subprocess.run(
            [sys.executable, "train.py"],
            cwd=str(ML_DIR),
            check=False,
        )

    _pip_install(ML_DIR / "requirements.txt")
    _pip_install(BE_DIR / "requirements.txt")
    _pip_install(FE_DIR / "requirements.txt")

    if ENV_FILE.is_file():
        import shutil

        shutil.copy2(ENV_FILE, BE_DIR / ".env")

    procs: list[tuple[str, subprocess.Popen]] = []

    procs.append(
        (
            "ml",
            _spawn(
                "ml",
                ML_DIR,
                ["uvicorn", "app:app", "--host", "127.0.0.1", "--port", "8000"],
            ),
        )
    )
    time.sleep(2)

    procs.append(
        (
            "api",
            _spawn(
                "api",
                BE_DIR,
                ["uvicorn", "main:app", "--host", "127.0.0.1", "--port", "5000"],
            ),
        )
    )
    time.sleep(2)

    # Listen on all interfaces so 127.0.0.1 and localhost both work reliably on Windows.
    ui_env = {
        "AGRO_API_URL": "http://127.0.0.1:5000",
        "AGRO_ML_URL": "http://127.0.0.1:8000",
    }
    procs.append(
        (
            "ui",
            _spawn(
                "ui",
                FE_DIR,
                [
                    "streamlit",
                    "run",
                    "app.py",
                    "--server.port",
                    "8501",
                    "--server.address",
                    "0.0.0.0",
                    "--browser.gatherUsageStats",
                    "false",
                    "--server.headless",
                    "true",
                ],
                extra_env=ui_env,
            ),
        )
    )

    print("Waiting for Streamlit on port 8501...")
    if not _wait_port("127.0.0.1", 8501, timeout=90.0):
        print("ERROR: Streamlit did not open port 8501 in time.")
        print(f"Read the log: {LOGS / 'ui.log'}")
        for _name, p in procs:
            p.terminate()
        return 1

    url = "http://127.0.0.1:8501/"
    print(f"OK - opening {url}")
    webbrowser.open(url)
    print("")
    print("Keep this window open (servers run in the background).")
    print("To stop: press Enter below, or use Task Manager to end the python.exe processes.")
    print(f"If the browser still refuses: wait 30s, refresh, then read {LOGS / 'ui.log'}")
    try:
        input("\nPress Enter here to STOP all AgroPredict servers...\n")
    except EOFError:
        time.sleep(3600)
    for _name, p in procs:
        p.terminate()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
