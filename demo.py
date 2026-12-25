"""Exercise the static dashboard and capture a synthetic six-scene walkthrough."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import subprocess
import tempfile
from threading import Thread

from playwright.sync_api import sync_playwright, expect

site=Path("site")
server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROME"))
    page=browser.new_page(viewport={"width":1360,"height":960})
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(f"http://127.0.0.1:{server.server_port}/")
    captions=[]

    def capture(caption):
        page.screenshot(path=Path(tmp)/f"scene{len(captions)}.png")
        captions.append(caption)

    rows=page.locator('.entry')
    view=page.locator('#view')
    expect(rows).to_have_count(6)
    expect(view).to_contain_text("3 of 5")
    page.screenshot(path=site/"overview.png")
    capture("The file covers three of five identities. A contractor and an agent are missing.")
    page.select_option('.stage','supplement')
    expect(view).to_contain_text('Unverified removals: A03')
    capture("The extra records are in. The agent should lose access, but there is no receipt.")
    page.select_option('.stage','retest')
    expect(page.locator('#heading')).to_contain_text('Supported')
    capture("The removal receipt supports this retest. Preserve the original gap in the workpapers.")
    rows.filter(has_text='AGT-004').click()
    expect(view).to_contain_text('R2')
    capture("A different check caught a self-approved refund. Suspend that action and escalate.")
    page.get_by_text('Risk & limits',exact=True).click()
    expect(view).to_contain_text('LLM06')
    page.screenshot(path=site/"limits.png")
    capture("The AI policy allows zero unauthorized actions. The CTO owns the escalation.")
    page.select_option('#filter','AI controls')
    expect(rows).to_have_count(52)
    page.fill('#q','AIR-002')
    expect(rows).to_have_count(1)
    page.get_by_text('Test procedure',exact=True).click()
    expect(view).to_contain_text('independence')
    capture("Find the red team review and check what evidence an independent reviewer needs.")
    with page.expect_download() as event:
        page.click('#download')
    assert json.loads(event.value.path().read_bytes())["control"]["id"]=="AIR-002"
    page.fill('#q','xyz-none')
    expect(page.locator('#download')).to_be_disabled()
    page.click('#reset')
    page.select_option('#filter','All controls')
    expect(rows).to_have_count(132)
    page.set_viewport_size({"width":375,"height":812})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    player=browser.new_page(viewport={"width":1360,"height":1060})
    for i,caption in enumerate(captions):
        html=Path(tmp)/"frame.html"
        html.write_text(f"""<!doctype html><meta charset="utf-8"><style>
        body{{margin:0;background:#102f42;color:white;font:600 25px/1.25 Arial,sans-serif}}
        img{{display:block}}div{{height:100px;display:flex;align-items:center;padding:0 36px;gap:28px}}
        b{{color:#b3ddd6;white-space:nowrap}}</style><img src="scene{i}.png">
        <div><b>0{i+1} / 06</b>{caption}</div>""",encoding="utf8")
        player.goto(html.as_uri())
        player.screenshot(path=Path(tmp)/f"frame{i}.png")
    browser.close()
    subprocess.run([os.environ.get("FFMPEG","ffmpeg"),"-loglevel","error","-y","-framerate","1/6",
                    "-i",str(Path(tmp)/"frame%d.png"),"-vf","fps=24","-c:v","libx264",
                    "-crf","16","-pix_fmt","yuv420p","-movflags","+faststart",
                    str(site/"walkthrough.mp4")],check=True)
server.shutdown()
