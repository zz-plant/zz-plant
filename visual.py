from catalog import *
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    for engine, opt in [
        (pw.chromium, {"executable_path": os.getenv("CHROME")}),
        (pw.webkit, {}),
    ]:
        b = engine.launch(**opt)
        page = b.new_page(viewport={"width": 1200, "height": 800})
        page.on("console", lambda msg: print(msg.text[:160]))
        page.goto(Path("index.html").resolve().as_uri())
        assert page.evaluate(
            "document.fonts.ready.then(()=>[...document.fonts].every(f=>f.status=='loaded'))"
        )
        page.screenshot(path=engine.name + ".png", full_page=True)
        for i, s in enumerate(stems):
            page.goto(Path(s + ".html").resolve().as_uri())
            page.evaluate("document.fonts.ready")
            for j, v in enumerate(examples[i]):
                page.locator("button").nth(j).click()
                assert page.locator("article").text_content() == v
                a = page.locator("article").screenshot()
                page.locator("article").evaluate(
                    "el=>el.style.fontFeatureSettings='\"calt\" 0'"
                )
                assert page.locator("article").screenshot() != a, (engine.name, v)
                page.locator("article").evaluate("el=>el.style.fontFeatureSettings=''")
            page.set_viewport_size({"width": 375, "height": 800})
            assert page.evaluate("document.body.scrollWidth<=innerWidth"), s
            page.set_viewport_size({"width": 1200, "height": 800})
            print(engine.name, s, "OK", flush=True)
        b.close()
