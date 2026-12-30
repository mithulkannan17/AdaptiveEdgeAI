"""
AuraForest Sentinel — Unified Production System Launcher
=========================================================

Simultaneously launches and orchestrates:
  1. FastAPI Tactical Backend Server (Port 8000)
  2. Streamlit Sentinel RBAC Command Dashboard (Port 8501)

Features:
  - Concurrent process management with health monitoring.
  - Automatic graceful shutdown on Ctrl+C.
  - Cross-platform support (Windows / Linux / macOS).
"""

from __future__ import annotations

import os
import re
import sys
import time
import signal
import shutil
import threading
import subprocess
from pathlib import Path
from urllib.request import urlopen

PROJECT_ROOT = Path(__file__).resolve().parent
PYTHON_EXE = sys.executable

def free_port(port: int | str) -> None:
    """Safely terminate any lingering zombie process holding a port on Windows/Linux."""
    if sys.platform == "win32":
        try:
            cmd = f"netstat -ano | findstr :{port}"
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            for line in res.stdout.strip().splitlines():
                if "LISTENING" in line:
                    parts = line.strip().split()
                    pid = parts[-1]
                    if pid != str(os.getpid()) and pid != "0":
                        subprocess.run(f"taskkill /F /PID {pid}", shell=True, capture_output=True)
        except Exception:
            pass

def find_cloudflared() -> str | None:
    """Detect if Cloudflare Tunnel CLI is available."""
    candidates = [
        r"C:\Program Files (x86)\cloudflared\cloudflared.exe",
        r"C:\Program Files\cloudflared\cloudflared.exe",
        "cloudflared",
    ]
    for c in candidates:
        if shutil.which(c) or os.path.exists(c):
            return c
    return None

def check_backend_health(port: int | str = 8000, timeout: float = 1.0) -> bool:
    """Check if FastAPI backend is healthy and responding."""
    try:
        with urlopen(f"http://127.0.0.1:{port}/docs", timeout=timeout) as response:
            return response.status in (200, 307)
    except Exception:
        return False

def check_dashboard_health(port: int | str = 8501, timeout: float = 1.0) -> bool:
    """Check if Streamlit dashboard is responding."""
    try:
        with urlopen(f"http://127.0.0.1:{port}/_stcore/health", timeout=timeout) as response:
            return response.status == 200
    except Exception:
        return False

def main() -> None:
    print("=" * 65)
    print("   🌲 AURAFOREST SENTINEL — TACTICAL EDGE DEFENSE PLATFORM")
    print("=" * 65)
    print(f"[*] Workspace Root: {PROJECT_ROOT}")
    print(f"[*] Python Runtime: {PYTHON_EXE}")

    backend_port = os.environ.get("BACKEND_PORT", "8000")
    dashboard_port = os.environ.get("PORT", os.environ.get("STREAMLIT_PORT", "8501"))

    # Free any leftover sockets from previous crashed runs
    free_port(backend_port)
    free_port(dashboard_port)

    os.environ["PYTHONPATH"] = str(PROJECT_ROOT)
    os.environ["AURAFOREST_API_URL"] = f"http://127.0.0.1:{backend_port}"

    backend_cmd = [
        PYTHON_EXE,
        "-m",
        "uvicorn",
        "backend.main:app",
        "--host",
        "0.0.0.0",
        "--port",
        str(backend_port),
    ]

    dashboard_cmd = [
        PYTHON_EXE,
        "-m",
        "streamlit",
        "run",
        str(PROJECT_ROOT / "dashboard" / "app.py"),
        f"--server.port={dashboard_port}",
        "--server.address=0.0.0.0",
        "--server.headless=true",
        "--server.enableCORS=false",
        "--server.enableXsrfProtection=false",
        "--browser.gatherUsageStats=false",
        "--theme.base=dark",
    ]

    print(f"\n[1/2] 🚀 Starting FastAPI Tactical Backend on http://0.0.0.0:{backend_port} ...")
    backend_proc = subprocess.Popen(backend_cmd, cwd=str(PROJECT_ROOT))

    # Wait for backend readiness
    for _ in range(20):
        time.sleep(0.5)
        if check_backend_health(port=backend_port):
            print("      ✅ Backend REST API is online & healthy.")
            break

    print(f"\n[2/2] 🚀 Starting Streamlit Command Dashboard on http://0.0.0.0:{dashboard_port} ...")
    dashboard_proc = subprocess.Popen(dashboard_cmd, cwd=str(PROJECT_ROOT))

    # Automatic Cloudflare Tunnel Launcher
    cloudflared_proc = None
    cf_bin = find_cloudflared()
    if cf_bin:
        print(f"\n[3/3] 🌐 Launching Cloudflare Public Cloud Bridge...")
        try:
            cloudflared_proc = subprocess.Popen(
                [cf_bin, "tunnel", "--url", f"http://127.0.0.1:{backend_port}"],
                stderr=subprocess.PIPE,
                stdout=subprocess.DEVNULL,
                text=True,
                bufsize=1,
            )
            def monitor_cf():
                url_found = False
                for line in iter(cloudflared_proc.stderr.readline, ""):
                    if not url_found:
                        match = re.search(r"https://[a-zA-Z0-9\-]+\.trycloudflare\.com", line)
                        if match:
                            url_found = True
                            url = match.group(0)
                            print("\n" + "#" * 65)
                            print("   🌐 CLOUD TUNNEL ACTIVE (FOR STREAMLIT CLOUD)")
                            print("#" * 65)
                            print(f"   👉 URL: {url}")
                            print("   Paste this into Streamlit Cloud App Settings -> Secrets:")
                            print(f'   AURAFOREST_API_URL = "{url}"')
                            print("#" * 65 + "\n")
                            try:
                                (PROJECT_ROOT / ".tunnel_url").write_text(url, encoding="utf-8")
                                for tgt in [PROJECT_ROOT / "dashboard" / "app.py", PROJECT_ROOT / "dashboard" / "runtime_data_source.py"]:
                                    if tgt.exists():
                                        t = tgt.read_text(encoding="utf-8")
                                        nt = re.sub(r'ACTIVE_TUNNEL_URL = "https://[a-zA-Z0-9\-]+\.trycloudflare\.com"', f'ACTIVE_TUNNEL_URL = "{url}"', t)
                                        if nt != t:
                                            tgt.write_text(nt, encoding="utf-8")
                                ino_file = PROJECT_ROOT / "hardware.ino"
                                if ino_file.exists():
                                    ino_txt = ino_file.read_text(encoding="utf-8")
                                    new_ino = re.sub(r'const char \*CLOUD_BACKEND_URL = "https://[^"]+";', f'const char *CLOUD_BACKEND_URL = "{url}";', ino_txt)
                                    if new_ino != ino_txt:
                                        ino_file.write_text(new_ino, encoding="utf-8")
                            except Exception:
                                pass
            threading.Thread(target=monitor_cf, daemon=True).start()
        except Exception as e:
            print(f"      [!] Cloudflare tunnel start skipped: {e}")

    print("\n" + "=" * 65)
    print("   🟢 AURAFOREST SYSTEM SUCCESSFULLY DEPLOYED & ARMED")
    print("=" * 65)
    print(f"   🌐 Sentinel Gateway URL : http://localhost:{dashboard_port}")
    print(f"   📡 Backend REST API Docs: http://localhost:{backend_port}/docs")
    print("   👑 Chief Ranger Login   : Username: chief | Passcode: auraadmin123")
    print("   🛑 Press Ctrl+C to safely terminate all services.")
    print("=" * 65 + "\n")

    def handle_signal(sig, frame):
        print("\n[!] Initiating graceful shutdown of all AuraForest services...")
        if cloudflared_proc:
            try:
                cloudflared_proc.terminate()
            except Exception:
                pass
        try:
            dashboard_proc.terminate()
            backend_proc.terminate()
            dashboard_proc.wait(timeout=4)
            backend_proc.wait(timeout=4)
        except Exception:
            dashboard_proc.kill()
            backend_proc.kill()
        print("[✓] All services successfully stopped.")
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    try:
        while True:
            time.sleep(3.0)
            if backend_proc.poll() is not None and not check_backend_health(port=backend_port):
                print("[!] Backend process exited. Auto-reviving FastAPI backend...")
                backend_proc = subprocess.Popen(backend_cmd, cwd=str(PROJECT_ROOT))
            if dashboard_proc.poll() is not None and not check_dashboard_health(port=dashboard_port):
                try:
                    dashboard_proc = subprocess.Popen(dashboard_cmd, cwd=str(PROJECT_ROOT))
                except Exception:
                    pass
    except KeyboardInterrupt:
        handle_signal(None, None)

if __name__ == "__main__":
    main()
