#!/usr/bin/env python3
"""Render a print-ready local HTML report to PDF with Chrome."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
import time
from pathlib import Path


CHROME_CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
)


def find_chrome() -> str:
    for candidate in CHROME_CANDIDATES:
        if Path(candidate).exists():
            return candidate
    for command in ("google-chrome", "chromium", "chromium-browser"):
        resolved = shutil.which(command)
        if resolved:
            return resolved
    raise SystemExit("Chrome or Chromium was not found.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("html", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--wait-ms", type=int, default=8000)
    parser.add_argument("--timeout", type=int, default=45)
    args = parser.parse_args()

    html = args.html.resolve()
    pdf = args.pdf.resolve()
    if not html.exists():
        raise SystemExit(f"Input HTML does not exist: {html}")

    pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.unlink(missing_ok=True)
    chrome = find_chrome()
    with tempfile.TemporaryDirectory(prefix="worldcup-pdf-") as profile:
        command = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--disable-background-networking",
            "--disable-component-update",
            "--disable-default-apps",
            "--disable-sync",
            "--no-sandbox",
            "--no-first-run",
            "--allow-file-access-from-files",
            f"--user-data-dir={profile}",
            "--run-all-compositor-stages-before-draw",
            f"--virtual-time-budget={args.wait_ms}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            html.as_uri(),
        ]
        process = subprocess.Popen(command)
        deadline = time.monotonic() + args.timeout
        previous_size = -1
        stable_checks = 0
        while process.poll() is None and time.monotonic() < deadline:
            time.sleep(0.5)
            current_size = pdf.stat().st_size if pdf.exists() else 0
            if current_size >= 10_000 and current_size == previous_size:
                stable_checks += 1
            else:
                stable_checks = 0
            previous_size = current_size
            if stable_checks >= 3:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                break
        else:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()

        if process.returncode not in (None, 0, -15) and not pdf.exists():
            raise SystemExit(f"Chrome PDF rendering failed with exit code {process.returncode}.")

    if not pdf.exists() or pdf.stat().st_size < 10_000:
        raise SystemExit(f"PDF rendering failed or produced an empty file: {pdf}")
    print(pdf)


if __name__ == "__main__":
    main()
