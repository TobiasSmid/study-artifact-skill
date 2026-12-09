#!/usr/bin/env python3
"""Copy Selective V2 into a study page's folder, trimmed to what the page uses.

Usage:  python3 prepare_site.py SITE_DIR

Run it after index.html is written (and again whenever the page starts using a new icon).
Writes SITE_DIR/ds/: tokens.css (without @font-face: the page loads Instrument Sans and
Geist Mono from Google Fonts), bundle.css (only the icons index.html uses), layout.css and
scrollbars.js. Prints the icons it kept and any icon name the page uses that does not exist.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# packaged skill: assets/selective-v2 next to scripts/; in the repo: the top-level selective-v2/ folder
DS = next(p for p in (os.path.join(HERE, "..", "assets", "selective-v2"), os.path.join(HERE, "..", "..", "selective-v2")) if os.path.isdir(p))

def main(site):
    page = open(os.path.join(site, "index.html"), encoding="utf-8").read()
    used = set(re.findall(r"sel-i-([a-z0-9-]+)", page)) | {"menu", "close"}  # the phone bar toggles these in script
    out = os.path.join(site, "ds"); os.makedirs(out, exist_ok=True)
    tokens = open(os.path.join(DS, "tokens.css"), encoding="utf-8").read()
    tokens = re.sub(r"@font-face\s*\{[^}]*\}\n?", "", tokens)
    open(os.path.join(out, "tokens.css"), "w", encoding="utf-8").write(tokens)
    bundle = open(os.path.join(DS, "components", "bundle.css"), encoding="utf-8").read()
    have = set(re.findall(r"^\.sel-i-([a-z0-9-]+)\{", bundle, re.M))
    lines = [l for l in bundle.split("\n") if not (m := re.match(r"\.sel-i-([a-z0-9-]+)\{", l)) or m.group(1) in used]
    open(os.path.join(out, "bundle.css"), "w", encoding="utf-8").write("\n".join(lines))
    for f, src in [("layout.css", "layout.css"), ("scrollbars.js", os.path.join("components", "scrollbars.js"))]:
        open(os.path.join(out, f), "w", encoding="utf-8").write(open(os.path.join(DS, src), encoding="utf-8").read())
    print(f"ds/ written: {len(used & have)} icons kept ({', '.join(sorted(used & have)) or 'none'})")
    if used - have:
        print("unknown icon names (look them up in assets/selective-v2/icons.json):", ", ".join(sorted(used - have)))

if __name__ == "__main__":
    main(sys.argv[1])
