# Study Outline

An Obsidian theme with a clear heading hierarchy and easy-to-scan study notes. It supports light and dark modes and styles all six heading levels, list markers, and indentation guides.

The root installation files match published version 3.6.2. That version was tested in Obsidian 1.15.1 on Windows. See the [UI test report](docs/ui-qa/2026-11-24/README.md).

## Preview

![Dark mode](screenshot.png)

![Light mode](screenshot-light.png)

## Installation

Find **Study Outline** in the Community themes browser under **Settings > Appearance**, or install it manually.

1. Download `manifest.json` and `theme.css` from the [latest published release](https://github.com/tutivsoft-com/obsidian-theme-study-outline/releases/latest).
2. Put both files in `.obsidian/themes/Study Outline/` in your vault.
3. Open **Settings > Appearance** and select **Study Outline**. Choose light or dark mode.

## Source checks

For the unpublished source, run `python test_theme.py -v` with `tinycss2` and `cssselect2` installed. The checks cover stylesheet syntax, heading sizes, list marker styling, palette contrast, version metadata and local README links.

See the [original design plan](PLAN.md) and the [MIT license](LICENSE).

Run `python check_render.py` with Python Playwright and its Chromium browser installed to check both stylesheets in offline HTML fixtures. See the [desktop and mobile browser results](docs/ui-qa/2026-12-17/README.md) for coverage and screenshots.

## Next source version

Source version 3.6.3. The smoke checks use the next source [manifest](next-release/manifest.json) and [stylesheet](next-release/theme.css). The root installation files remain at published version 3.6.2. This next version is not published.
