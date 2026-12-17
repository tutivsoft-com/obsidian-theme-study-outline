"""Offline CSS integration checks. Run with --capture to save fixture images."""
import sys
from io import BytesIO
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs/ui-qa/2026-12-17"

# Stand in for the host rules that consume Obsidian variables.
BASE = """
body { margin:0; padding:24px; font:16px/1.45 system-ui;
       color:var(--text-normal); background:var(--background-primary) }
header { color:var(--text-muted); font-size:13px; letter-spacing:1px }
ul { border-left:1px solid var(--indentation-guide-color); padding-left:24px }
li { margin-block:var(--list-spacing) }
li::marker { color:var(--list-marker-color) }
a { color:var(--link-color) }
a:hover { color:var(--text-accent-hover) }
::selection { background:var(--text-selection) }
mark { color:inherit; background:var(--text-highlight-bg) }
pre { background:var(--code-background); color:var(--code-normal); padding:12px }
input,button { font:inherit; color:inherit; accent-color:var(--interactive-accent) }
input { background:var(--background-modifier-form-field);
        border:1px solid var(--background-modifier-border); padding:6px }
button { background:var(--interactive-accent); color:var(--text-on-accent);
         padding:6px 12px; border:none }
button:hover { background:var(--interactive-accent-hover) }
.cm-content,details,.menu { background:var(--background-secondary); padding:12px }
.cm-content { white-space:pre-wrap; line-height:1.9 }
h6 { font-style:var(--h6-style) }
""" + "".join(
    f"h{i} {{font-size:var(--h{i}-size); color:var(--h{i}-color);"
    f"font-weight:var(--h{i}-weight); margin:12px 0}}" for i in range(1, 7)
)

SCENES = {
    "outline": """<h1>Coastal ecology</h1><h2>Intertidal life</h2>
        <h3>Rock pools</h3><h4>Adaptations</h4><h5>Water retention</h5>
        <h6>Field example</h6>Snails seal their shells at <mark>low tide</mark>.""",
    "tasks": """<h2>Field checklist</h2><details><summary>North shore</summary>
        <ul><li>Survey pools<ul><li><label><input type=checkbox> Record depth</label></li>
        <li>Count limpets</li></ul></li><li>Compare transects</li></ul></details>""",
    "editor": """<h2>Source notes</h2><div class="markdown-source-view mod-cm6">
        <div class="cm-contentContainer"><div class="cm-content" contenteditable>## Tide log
- High water at noon
- Measure pool depth
- Repeat after one hour</div></div></div>""",
    "code": """<h2>Population density</h2><a href="#sample">Jump to sample</a>
        <pre id="sample"><span style="color:var(--code-comment)"># Per square metre</span>
<span style="color:var(--code-keyword)">def</span> <span style="color:var(--code-function)">density</span>(n, area):
    return n <span style="color:var(--code-operator)">/</span> area

unit = <span style="color:var(--code-string)">"per m²"</span></pre>""",
    "controls": """<h2>Find a note</h2><form class="modal">
        <input aria-label="Query" required placeholder="Topic"></form>
        <p class="menu"><button type="button" onclick="this.textContent='Opened'">Open note</button></p>""",
}


def exercise(page, scene, mobile, capture):
    def style(selector, prop):
        return page.locator(selector).evaluate("(el,p)=>getComputedStyle(el)[p]", prop)

    def focus(offset="-2px"):
        assert style(":focus-visible", "outlineWidth") == "2px"
        assert style(":focus-visible", "outlineStyle") == "solid"
        assert style(":focus-visible", "outlineColor") in (
            "rgb(36, 78, 154)", "rgb(164, 200, 255)"
        )
        assert style(":focus-visible", "outlineOffset") == offset

    key = page.keyboard.press
    if scene == "outline":
        for size in (16, 21):
            page.locator("body").evaluate("(e,s)=>e.style.fontSize=s+'px'", size)
            sizes = [float(style(f"h{i}", "fontSize")[:-2]) for i in range(1, 7)]
            assert all(a > b for a, b in zip(sizes, sizes[1:]))
            assert sizes[-1] == size and style("h6", "fontStyle") == "italic"
        assert style("h2", "borderBottomWidth") == "1px"
        page.locator("body").evaluate("e=>e.style.fontSize=''")
    elif scene == "tasks":
        page.click("summary")
        task = page.locator("input")
        task.check()
        assert task.is_checked()
        capture()
        task.uncheck()
        page.click("summary")
        assert not task.is_visible()
        return
    elif scene == "editor":
        key("Tab")
        focus("2px")
        assert style(".cm-content", "paddingLeft") == ("8px" if mobile else "12px")
        before = page.inner_text(".cm-content")
        page.keyboard.type("Draft")
        assert "Draft" in page.inner_text(".cm-content")
        key("Control+z")
        assert page.inner_text(".cm-content") == before
        key("Control+a")
        assert page.evaluate("getSelection().toString().includes('Tide log')")
    elif scene == "code":
        original = style("a", "color")
        page.hover("a")
        assert style("a", "color") != original
        page.click("a")
        assert page.evaluate("location.hash") == "#sample"
        page.go_back()
    else:
        key("Tab")
        focus()
        assert page.locator("input").evaluate("e=>!e.checkValidity()")
        page.keyboard.type("Ecology")
        assert page.locator("input").evaluate("e=>e.checkValidity()")
        key("Tab")
        focus()
        original = style("button", "backgroundColor")
        page.hover("button")
        assert style("button", "backgroundColor") != original
        capture()
        page.click("button")
        assert page.inner_text("button") == "Opened"
        return
    capture()


def run(browser, folder, mobile, mode):
    layout = "mobile" if mobile else "desktop"
    page = browser.new_page(viewport={"width": 375 if mobile else 700, "height": 480},
                            is_mobile=mobile, has_touch=mobile, offline=True)
    page.set_content('<meta name="viewport" content="width=device-width"><header></header><main></main>')
    page.add_style_tag(content=BASE)
    page.add_style_tag(content=(folder / "theme.css").read_text(encoding="utf8"))
    page.locator("body").evaluate("(e,s)=>e.className=s", f"theme-{mode}" + (" is-mobile" if mobile else ""))
    page.locator("header").evaluate("(e,s)=>e.textContent=s", f"STUDY OUTLINE   /   {mode.upper()}   /   {layout.upper()}")
    for name, html in SCENES.items():
        wrapper = "modal" if name == "controls" else "workspace-leaf-content markdown-rendered"
        page.locator("main").evaluate("(e,v)=>{e.className=v[0];e.innerHTML=v[1]}", [wrapper, html])
        page.mouse.move(1, 1)

        def capture():
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            if "--capture" in sys.argv and folder != ROOT:
                from PIL import Image
                OUT.mkdir(parents=True, exist_ok=True)
                shot = Image.open(BytesIO(page.screenshot(full_page=True)))
                shot.save(OUT / f"{layout}-{mode}-{name}.webp", lossless=True)

        exercise(page, name, mobile, capture)
    page.close()
    print(folder.name, layout, mode, "passed")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for source in (ROOT, ROOT / "next-release"):
                for narrow in (False, True):
                    for palette in ("light", "dark"):
                        run(browser, source, narrow, palette)
        finally:
            browser.close()
