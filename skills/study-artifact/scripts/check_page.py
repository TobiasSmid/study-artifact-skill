#!/usr/bin/env python3
"""Check a study page before publishing.

Usage:  python3 check_page.py SITE_DIR [OUT_DIR]

Serves SITE_DIR (must contain index.html) on localhost, then with headless Chromium:
  - collects console errors and uncaught exceptions
  - checks for sideways scroll at 390px (prints the offending elements)
  - clicks every MCQ's first option, every gate and hint button, starts the quiz
  - saves screenshots: desktop top, phone top, dark mode top, plus every section on desktop
Look at the screenshots once, fix what is broken, publish. Don't loop.
"""
import asyncio, functools, http.server, os, socketserver, sys, threading

def serve(d):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Quiet, directory=d)
    s = socketserver.TCPServer(("127.0.0.1", 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]

WIDE = """()=>{const out=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>window.innerWidth+2){let p=e.parentElement,ok=false;while(p){if(['auto','scroll'].includes(getComputedStyle(p).overflowX)){ok=true;break}p=p.parentElement}if(!ok)out.push(((e.closest('section')||{}).id||'')+' '+e.tagName+'.'+e.className+' right='+Math.round(r.right)+' "'+(e.textContent||'').trim().slice(0,40)+'"')}});return out.slice(0,15)}"""

async def main(site, out):
    from playwright.async_api import async_playwright
    port = serve(site); url = f"http://127.0.0.1:{port}/index.html"
    os.makedirs(out, exist_ok=True); errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, h, scheme in [("desktop", 1280, 900, "light"), ("phone", 390, 844, "light"), ("dark", 1280, 900, "dark")]:
            pg = await b.new_page(viewport={"width": w, "height": h}, color_scheme=scheme)
            pg.on("console", lambda m, n=name: errs.append(f"[{n}] console.{m.type}: {m.text}") if m.type == "error" else None)
            pg.on("pageerror", lambda e, n=name: errs.append(f"[{n}] exception: {e}"))
            await pg.goto(url, wait_until="load"); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f"{out}/{name}-top.png")
            if name == "phone":
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                print(f"phone scrollWidth {sw} (should be 390)")
                if sw > 392: print("  too wide:\n  " + "\n  ".join(await pg.evaluate(WIDE)))
            if name == "desktop":
                ids = await pg.evaluate("[...document.querySelectorAll('section.sec[id]')].map(s=>s.id)")
                for sid in ids:
                    await pg.evaluate(f"document.getElementById('{sid}').scrollIntoView()"); await pg.wait_for_timeout(150)
                    await pg.screenshot(path=f"{out}/section-{sid}.png")
                early = await pg.evaluate("[...document.querySelectorAll('.gate .ga, .qnote, .ans')].filter(e=>e.offsetParent).length")
                if early: print(f"WARNING: {early} answer/feedback blocks are visible before any click (check [hidden] vs display rules)")
                n = await pg.evaluate("""()=>{let n=0;document.querySelectorAll('[data-mcq] .opt[data-i="0"]').forEach(b=>{b.click();n++});
                  document.querySelectorAll('.gate .gbtn, [data-open] .hb, [data-open] .ab').forEach(b=>b.click());
                  const q=document.getElementById('qs');if(q)q.click();return n}""")
                await pg.wait_for_timeout(300)
                print(f"clicked {n} MCQs; meter: {await pg.inner_text('#meter')}")
        await b.close()
    print("\n".join(errs) if errs else "no console errors")
    print(f"screenshots in {out}")

if __name__ == "__main__":
    site = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(site, "..", "shots")
    asyncio.run(main(os.path.abspath(site), os.path.abspath(out)))
