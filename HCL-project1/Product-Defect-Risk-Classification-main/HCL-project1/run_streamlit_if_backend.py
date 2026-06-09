import json
import os
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BACKEND_HOST = os.environ.get("BACKEND_HOST", "127.0.0.1")
BACKEND_PORT = os.environ.get("BACKEND_PORT", "8000")
BACKEND_URL = os.environ.get("BACKEND_URL", f"http://{BACKEND_HOST}:{BACKEND_PORT}")
STREAMLIT_PORT = os.environ.get("STREAMLIT_PORT", "8501")

health_url = urljoin(BACKEND_URL, "/health")

print(f"Checking FastAPI backend at {health_url}...")
try:
    request = Request(health_url, headers={"Accept": "application/json"})
    with urlopen(request, timeout=3) as response:
        content = response.read().decode("utf-8")
        data = json.loads(content)
    if data.get("status") != "ok":
        raise ValueError(f"Backend health check returned unexpected status: {data}")
except (HTTPError, URLError, ValueError, OSError) as exc:
    print("\nERROR: FastAPI backend is not connected or healthy.")
    print("Please start the backend first, then rerun this script.")
    print(f"Backend check failed: {exc}")
    sys.exit(1)

print("Backend is connected and healthy. Starting Streamlit...")
streamlit_cmd = [
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "frontend/app.py",
    "--server.port",
    STREAMLIT_PORT,
]
subprocess.run(streamlit_cmd, check=True)
