"""Stamps tools/engine.js into every scene, at //@ENGINE or over the block stamped before.
Run after editing engine.js: python3 tools/stamp_engine.py"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
engine = (root / "tools" / "engine.js").read_text().rstrip("\n") + "\n      // ---- end engine\n"
block = re.compile(r"      // ---- engine \(same in every scene\).*?      // ---- end engine\n", re.S)
for f in sorted((root / "compositions").glob("*.html")):
    s = f.read_text()
    if "//@ENGINE\n" in s:
        s = s.replace("//@ENGINE\n", engine)
    elif block.search(s):
        s = block.sub(lambda m: engine, s)
    else:
        print("no engine slot:", f.name); continue
    f.write_text(s)
    print("stamped", f.name)
