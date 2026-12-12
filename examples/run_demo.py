"""Build and lint a responsive sunset banner with the standalone CLI."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw


CLI = Path(__file__).resolve().parents[1] / "scripts" / "webp_me_daddy.py"


def demo(folder: Path) -> None:
    source = folder / "sunset.png"
    sunset = Image.new("RGB", (1600, 900), "#ed9775")
    draw = ImageDraw.Draw(sunset)
    draw.ellipse((650, 180, 950, 480), fill="#fff2c1")
    draw.rectangle((0, 450, 1599, 899), fill="#17637a")
    for y in range(466, 820, 27):
        half_width = (900 - y) // 3
        draw.rectangle((800 - half_width, y, 800 + half_width, y + 5), fill="#efb881")
    sunset.save(source)

    alt = "A peach sky reflects on blue water beneath the setting sun."
    manifest = folder / "manifest.json"
    subprocess.run(
        [
            sys.executable, CLI, "prepare", source, "--recipe", "hero-banner",
            "--usage-key", "home.hero", "--usage-alt", alt, "--seo-subject", "Sunset at sea",
            "--public-root", folder, "--write-sidecar", "--manifest", manifest,
        ],
        check=True,
    )
    subprocess.run([sys.executable, CLI, "lint", manifest, "--strict"], check=True)

    metadata = json.loads(source.with_suffix(".json").read_text(encoding="utf-8"))
    html = metadata["snippets"]["targets"]["html"]["markup"]
    if f'alt="{alt}"' not in html:
        raise ValueError("The HTML snippet lost its usage-specific alt text.")
    for width in (640, 960, 1280, 1600):
        name = "sunset.webp" if width == 1600 else f"sunset-{width}w.webp"
        with Image.open(folder / name) as image:
            image.load()
            if image.format != "WEBP" or image.size != (width, width * 9 // 16):
                raise ValueError(f"Unexpected banner format or size for {name}")
        if f"/{name} {width}w" not in html:
            raise ValueError(f"Missing responsive source for {name}")
    print("Verified four WebP sizes, responsive HTML and alt text.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Keep the example files in a new folder.")
    output = parser.parse_args().output
    if output is None:
        with tempfile.TemporaryDirectory() as scratch:
            demo(Path(scratch))
    else:
        output.mkdir(parents=True, exist_ok=False)
        demo(output.resolve())
