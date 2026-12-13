# Webp Me Daddy 🖼️

![Licence](https://img.shields.io/badge/licence-MIT-blue?style=flat-square) ![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square) ![Claude Skill](https://img.shields.io/badge/Claude-skill-d97757?style=flat-square) ![Shadewater Labs](https://img.shields.io/badge/Shadewater%20Labs-%E2%9A%97%EF%B8%8F-6b4fa2?style=flat-square) [![Release](https://img.shields.io/github/v/release/BrinShadewater/Webp-Me-Daddy-Skill?style=flat-square)](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill/releases/latest)

[Release notes](RELEASE.md) · [Changelog](CHANGELOG.md)

A recipe-driven WebP pipeline for website images. You tell it what the image is *for*, not what to do to it, and it handles the rest: optimized variants, responsive sets, structured metadata, accessibility-safe alt text, framework snippets, and a manifest you can actually lint.

Regrettable name. Genuinely useful tool.

## 🌅 One sunset, four sizes

> The [v2.3.0](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill/releases/tag/v2.3.0) ZIP includes the sunset demo. It makes all four files. Keep this page open for the size comparison, added after that release.

A phone shouldn't have to download the whole ocean. Give the `hero-banner` recipe one 1,600 × 900 PNG and it makes four files for the browser to choose from.

![Sunset banner outputs. 640 × 360 is 2,214 bytes. 960 × 540 is 3,324 bytes. 1,280 × 720 is 4,652 bytes. 1,600 × 900 is 6,004 bytes.](docs/sunset-sizes.png)

The demo drew a **7,603-byte PNG**. On a fresh load at 390 CSS pixels wide and 1× pixel density, Chrome picked `sunset-640w.webp` from the generated `srcset`. That's **2,214 bytes** for the banner. These are file sizes from one run with Pillow 13.0.0. The encoder, artwork and screen all matter.

<details>
<summary>Compare the files in your demo folder</summary>

| File | Width | Bytes |
|---|---:|---:|
| `sunset-640w.webp` | 640 | 2,214 |
| `sunset-960w.webp` | 960 | 3,324 |
| `sunset-1280w.webp` | 1,280 | 4,652 |
| `sunset.webp` | 1,600 | 6,004 |

</details>

## 📦 Install

**Try the ZIP.** Download the versioned ZIP from [the latest release](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill/releases/latest) under **Assets**. Extract it and open a terminal in the folder containing `SKILL.md` and `scripts`. No agent or Git required.

```shell
python -m pip install Pillow
python examples/run_demo.py --output demo
```

Use a fresh output folder. The demo checks all four sizes, the manifest and the alt text. Open `demo/sunset.json` and look for `snippets.targets.html.markup`. Its `sizes="100vw"` assumes the banner fills the viewport. Change that value if the image lives in a narrower column.

Run `python examples/run_demo.py` without `--output` for a disposable test. For copyable HTML, see the [responsive WebP example on Shadewater Labs](https://shadewaterlabs.com/projects/webp-example). [Share your result](#share-a-result).

**As an agent skill** (Claude Code, Codex) — clone it into your skills directory so the
agent picks up `SKILL.md`:

```shell
git clone https://github.com/BrinShadewater/Webp-Me-Daddy-Skill ~/.claude/skills/webp-me-daddy
```

Codex users: swap `~/.claude/skills` for `~/.codex/skills`. Then ask your agent to prepare,
batch, audit, or lint images and it will use the recipes below.

**Standalone from Git**

```shell
git clone https://github.com/BrinShadewater/Webp-Me-Daddy-Skill
cd Webp-Me-Daddy-Skill
python -m pip install Pillow
python scripts/webp_me_daddy.py --help
```

**Optional animation support.** Only `animate` needs [Transparent Gif Loop](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/releases/latest). Extract its ZIP beside this tool so the script is at `../Transparent-Gif-Loop-Skill/scripts/process_gif.py`. For a Git install, run this from inside `Webp-Me-Daddy-Skill`.

```shell
git clone https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill ../Transparent-Gif-Loop-Skill
```

Already have a copy elsewhere? Set `TRANSPARENT_GIF_LOOP_DIR` to the companion folder containing `scripts/process_gif.py`.

## 🎯 The Idea

Most image tooling makes you specify dimensions, quality, and crop by hand for every asset, which means every site ends up with images that were each optimized slightly differently by a slightly different mood.

This pipeline replaces that with **recipes**. A `hero-banner` and a `review-hero` and a `profile-avatar` have different correct answers for size, crop bias, and compression, and those answers should live in the tool rather than in your head. Pick the recipe that matches the slot and the output is consistent across the whole site.

## ⚙️ Requirements

- Python 3.10+
- Pillow with WebP support

`scripts/webp_me_daddy.py` is the entrypoint. (`scripts/prepare_image.py` is a legacy shim kept for older call sites — new work should not use it.)

## 🚀 Quick Start

Prepare a single image against a recipe:

```shell
python scripts/webp_me_daddy.py prepare public/source-image.jpg --recipe review-hero --seo-subject "Bugonia movie review art" --seo-context "Brin Shadewater notes page" --framing subject --usage-key "notes.bugonia.hero" --public-root public --write-sidecar --manifest image-manifest.json
```

Lint the manifest before shipping.

```shell
python scripts/webp_me_daddy.py lint image-manifest.json --strict
```

For a batch, put the original covers in a separate `covers` folder and **always start with a dry run**.

```shell
python scripts/webp_me_daddy.py batch covers --recipe blog-cover --dry-run --manifest batch-preview.json --proof-contact-sheet batch-proof.png
```

## 🧪 Commands

| Command | What it does |
|---|---|
| `prepare` | Process one image against a recipe |
| `batch` | Process a folder; supports contact-sheet proofs |
| `lint` | Validate a manifest against the output contract |
| `audit` | Inspect an existing project's image set, with optional autofix |
| `snippets` | Emit framework markup (e.g. React) for a usage key |
| `proof` | Render a proof for a specific usage key |
| `seo-handoff` | Apply an SEO tool's image recommendations |
| `animate` | Route to the transparent-gif-loop cleanup path |
| `cleanup` | Find and report orphaned/superseded assets |

## 🧭 Recipes

Pick the recipe that matches the slot. Choose from `hero-banner`, `review-hero`, `blog-cover`, `profile-avatar`, `card-thumbnail`, `poster`, `story-cover`, `logo-lockup` and `logo-grid`.

Use `--framing subject|text|balanced` when the crop needs intent rather than just a hotspot. Poster-to-landscape crops bias toward `subject` automatically, because cropping a poster to a banner without that bias reliably decapitates someone.

## 🛑 Rules That Exist For A Reason

- **Dry-run before `batch` and `cleanup`.** Both touch a lot of files. Confirm before the real run.
- **No upscaling by default.** Small sources stay small unless you explicitly pass `--allow-upscale` and accept the tradeoff.
- **Animated assets do not belong here.** Route them to `transparent-gif-loop` instead of forcing them through the still-image path — that's what `animate` is for.
- **Check transparent logos before blaming the layout.** Wordmarks often ship with baked-in headroom or off-centre padding. The audit reports when a logo's visible alpha box is much smaller or off-centre inside its canvas, which is usually the actual bug.

## 🗺️ Project Map

```text
SKILL.md                     Skill definition and the full workflow
scripts/webp_me_daddy.py     v2 entrypoint (CLI)
scripts/webp_me_daddy_core.py  Recipes, processing, manifest and contract logic
scripts/prepare_image.py     Legacy shim — do not build on this
scripts/generate_explainer_pdf.py  Explainer PDF generation
scripts/test_prepare_image.py      Tests
references/                  Messaging, roadmap, and SEO guidelines
assets/                      Sample and reference art
agents/                      Agent-facing config
```

## ♿ Accessibility

Alt text is part of the output contract, not a nice-to-have. `--usage-alt` sets it explicitly; the pipeline will not pretend a missing alt string is fine, and `lint --strict` will say so.

## Share a result

Did the browser pick the file you expected? [Tell me what happened](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill/issues/new?template=share_a_result.yml) on your own site or in the sunset demo. A version, a recipe and one observation are enough. Dimensions and file sizes help if you have them.

The form opens a public GitHub issue and requires sign-in. Keep private links and original images on your machine. I’ll only feature a result here if you opt in.

## 🔗 Related

- **[transparent-gif-loop](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill)** — the animated-asset counterpart. This pipeline calls it under the hood for `animate`.
