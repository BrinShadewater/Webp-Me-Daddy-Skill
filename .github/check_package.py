"""Check an extracted release offline. Only run on a trusted copy of the project."""

import ast
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = """
README.md LICENSE RELEASE.md CHANGELOG.md
scripts/webp_me_daddy.py
scripts/webp_me_daddy_core.py
scripts/test_prepare_image.py
examples/run_demo.py
docs/sunset-sizes.png
""".split()
SKILLS = {
    "webp-me-daddy": "SKILL.md",
}


def check_files():
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            raise SystemExit(f"Missing {name}")
    for name, path in SKILLS.items():
        text = (ROOT / path).read_text("utf-8")
        front = re.match(r"---\n(.+?)\n---\n", text, re.S)
        if not front or f"name: {name}" not in front[1].splitlines() or "description: " not in front[1]:
            raise SystemExit(f"Invalid skill header in {path}")

    for path in ROOT.rglob("*"):
        local = path.relative_to(ROOT)
        if path.name in {"identifiers.local.txt", "scrub_private.txt", ".env", ".git"}:
            raise SystemExit(f"Local file in archive: {local}")
        if path.suffix == ".py":
            ast.parse(path.read_bytes(), filename=str(local))
        if path.suffix == ".md":
            text = re.sub(r"```.*?```", "", path.read_text("utf-8-sig"), flags=re.S)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in link or link.startswith(("#", "mailto:")):
                    continue
                target = (path.parent / unquote(link.split("#")[0])).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    raise SystemExit(f"{local}: broken local link {link}")


def check_example(home):
    env = dict(os.environ, PYTHONUTF8="1", HOME=str(home), USERPROFILE=str(home))

    def run(*args, cwd=ROOT):
        subprocess.run([sys.executable, *args], cwd=cwd, env=env, check=True)

    run("scripts/test_prepare_image.py")
    run("examples/run_demo.py")


if __name__ == "__main__":
    check_files()
    with tempfile.TemporaryDirectory() as tmp:
        check_example(Path(tmp))
    print("Package checks passed.")
