import functools
import http.server
import socketserver
import subprocess
import sys
import threading
import time
from pathlib import Path

PORT = 8000
DIRECTORY = "./dest"

WATCH_DIRECTORY = Path(".")
WATCH_EXTENSIONS = {".py", ".html", ".css"}
IGNORE_DIRECTORIES = {".git", "__pycache__", ".venv", "venv"}


# Run deploy.py whenever changes are detected
def run_deploy():
    print("\nRunning deploy.py...")
    result = subprocess.run([sys.executable, "deploy.py"], check=False)
    print(f"Deploy finished (exit code: {result.returncode})")


# Take a snapshot of the project files
def get_snapshot():
    snapshot = {}

    paths = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split("\0")

    for filename in paths:
        if not filename:
            continue

        path = Path(filename)

        if path.suffix not in WATCH_EXTENSIONS:
            continue

        try:
            stat = path.stat()
            snapshot[filename] = (stat.st_mtime_ns, stat.st_size)
        except OSError:
            pass

    return snapshot


# Watch for file changes
def watch_files():
    previous = get_snapshot()

    print("Watching for file changes...")

    while True:
        time.sleep(0.5)

        current = get_snapshot()

        if current != previous:
            previous = current

            # Wait for multiple rapid saves to settle
            time.sleep(0.5)
            previous = get_snapshot()

            run_deploy()


# Run initial deployment
run_deploy()

# Start file watcher in background
watcher = threading.Thread(target=watch_files, daemon=True)
watcher.start()

# Start static file server
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIRECTORY)

with socketserver.ThreadingTCPServer(("", PORT), handler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    print("Press Ctrl+C to stop.")
    httpd.serve_forever()
