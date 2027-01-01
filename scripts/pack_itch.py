#!/usr/bin/env python3
"""
Itch.io HTML5 Release Packager for 《零号证词：冬夜列车》.
Checks 100% offline compliance (zero external CDN URLs), runs formal story
verification, and outputs a flat-root uploadable zip under dist/.
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist"
ZIP_NAME = "zero-testimony-winter-express-itch.zip"

SHIP_FILES = [
    "index.html",
    "graph.html",
    "style.css",
    "app.js",
    "data/story.json",
    "data/story-bundle.js",
    "data/i18n_en.json",
    "data/i18n-en-bundle.js",
]

# Reject external network loads in shipped frontend assets (SVG xmlns URI is fine)
EXTERNAL_LOAD_RE = re.compile(
    r"""(?:src|href)\s*=\s*["']https?://|url\(\s*["']?https?://|@import\s+["']https?://""",
    re.IGNORECASE,
)


def assert_offline_clean():
    violations = []
    for rel in SHIP_FILES:
        path = ROOT / rel
        if not path.exists():
            violations.append(f"Missing required file: {rel}")
            continue
        if rel.endswith((".html", ".css", ".js")):
            text = path.read_text(encoding="utf-8")
            for match in EXTERNAL_LOAD_RE.finditer(text):
                violations.append(f"External resource reference in {rel}: {match.group(0)}")
    if violations:
        print("OFFLINE CHECK FAILED:")
        for v in violations:
            print(f"  - {v}")
        sys.exit(1)
    print("[OK] Offline integrity check passed (0 external CDN/network links).")


def run_story_verifier():
    verify_script = ROOT / "scripts" / "verify_story.py"
    proc = subprocess.run(
        [sys.executable, str(verify_script)],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        print("STORY VERIFIER FAILED:")
        print(proc.stdout)
        print(proc.stderr)
        sys.exit(1)
    print("[OK] Formal story graph verifier passed.")


def build_zip():
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = DIST_DIR / ZIP_NAME

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in SHIP_FILES:
            src = ROOT / rel
            zf.write(src, arcname=rel)

    print(f"[OK] Built itch.io package: {zip_path}")
    print("--- Package Manifest ---")
    total_raw = 0
    with zipfile.ZipFile(zip_path, "r") as zf:
        for info in zf.infolist():
            total_raw += info.file_size
            print(f"  {info.filename:<26} raw={info.file_size:>7} B   compressed={info.compress_size:>6} B")
    zip_size = zip_path.stat().st_size
    print(f"Total raw: {total_raw} B | Zip size: {zip_size} B ({zip_size / 1024:.1f} KB)")


def main():
    assert_offline_clean()
    run_story_verifier()
    build_zip()


if __name__ == "__main__":
    main()
