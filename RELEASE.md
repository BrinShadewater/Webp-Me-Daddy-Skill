# Webp Me Daddy v2.3.0

**One sunset. Four sizes. A manifest you can lint.**

Give the pipeline a slot like `hero-banner` and a source image. It builds responsive WebPs, records what it made and writes markup you can use.

## In this release

- Package the existing 2.3.0 recipe pipeline, usage-specific alt text, framework snippets and manifest tools.
- Add an offline sunset demo that checks all four widths, the responsive HTML and the alt text, then runs strict lint.
- Correct the quick start so the first conversion writes the manifest the next command needs.

## Try it

Extract `Webp-Me-Daddy-Skill-v2.3.0.zip` and open a terminal inside `Webp-Me-Daddy-Skill`.
Install Pillow with `python -m pip install Pillow` and run `python examples/run_demo.py --output demo`. Inspect `demo/sunset.json` for the markup and `demo/manifest.json` for the asset record.

## What the checks cover

[Release checks](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill/actions/workflows/release-checks.yml) run on Windows and Linux with Python 3.10 and 3.12. The CLI suite exercises the animation companion. The standalone banner demo checks four widths, markup and strict manifest lint.

The optional `animate` command needs [Transparent Gif Loop](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/releases/tag/v0.1.0) alongside this folder. Review crops and alt text in context.

[Full guide](README.md) · [Changelog](CHANGELOG.md) · [MIT licence](LICENSE)
