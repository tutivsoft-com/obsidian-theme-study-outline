# Study Outline browser checks, 17 December 2026

All 40 fixture cases passed in headless Chromium 151.0.7922.34. Both the published 3.6.2 stylesheet and the unpublished 3.6.3 stylesheet ran through five examples in two palettes at desktop (700 × 480) and mobile (375 × 480) sizes. Only the version comment differs between the stylesheets.

From the repository root, run `python -B -m unittest -q` with tinycss2 and cssselect2 for the six source checks. All six passed. Run `python -B check_render.py` with Playwright and Chromium for the browser checks. Add `--capture` with Pillow installed to replace the images below with fresh 3.6.3 captures.

The [fixture](../../../check_render.py) supplies sample HTML, host styles that consume theme variables and synthetic interactions. The mobile layout uses touch emulation and the Obsidian mobile class. No native Obsidian instance, vault, theme installation or platform integration was tested in this run. See the [earlier Windows session](../2026-11-24/README.md) for historical in-app results.

## Screenshots and checks

All 20 images were reviewed for readability and clipping. The browser also checked for horizontal overflow in each example.

| Example | Desktop light | Desktop dark | Mobile light | Mobile dark |
| --- | --- | --- | --- | --- |
| Six descending heading sizes at 16 and 21 px base text, italic H6 and H2 divider | [desktop light](desktop-light-outline.webp) | [desktop dark](desktop-dark-outline.webp) | [mobile light](mobile-light-outline.webp) | [mobile dark](mobile-dark-outline.webp) |
| Expand, check, uncheck and collapse a nested list | [desktop light](desktop-light-tasks.webp) | [desktop dark](desktop-dark-tasks.webp) | [mobile light](mobile-light-tasks.webp) | [mobile dark](mobile-dark-tasks.webp) |
| Keyboard focus, mobile padding, edit, undo and select all | [desktop light](desktop-light-editor.webp) | [desktop dark](desktop-dark-editor.webp) | [mobile light](mobile-light-editor.webp) | [mobile dark](mobile-dark-editor.webp) |
| Syntax colors, link hover, jump to sample and Back | [desktop light](desktop-light-code.webp) | [desktop dark](desktop-dark-code.webp) | [mobile light](mobile-light-code.webp) | [mobile dark](mobile-dark-code.webp) |
| Empty and filled required field, modal and menu focus, button hover and activation | [desktop light](desktop-light-controls.webp) | [desktop dark](desktop-dark-controls.webp) | [mobile light](mobile-light-controls.webp) | [mobile dark](mobile-dark-controls.webp) |
