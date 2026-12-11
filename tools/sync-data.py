#!/usr/bin/env python3
"""Push data/sections.js into index.html's inline section data.

index.html is self-contained on purpose: fonts, motion and the section data are
all inlined, so the library can never be empty because an external file failed
to load. data/sections.js stays the readable source; run this after editing it.

A specimen may legitimately ship its own inline <script>. Its "</script" is
escaped to "<\\/script" in the inlined copy only, so the HTML parser does not
close the data block early; it evaluates back to the exact bytes at runtime and
on copy, which is what keeps "the preview is the code you copy" true.
"""
import pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
html_path, data_path = root / "index.html", root / "data" / "sections.js"
html = html_path.read_text(encoding="utf-8")
data = data_path.read_text(encoding="utf-8")

OPEN = "<script>\n/* Groundtruth section library"
try:
    start = html.index(OPEN)
except ValueError:
    sys.exit("could not find the inline data block in index.html")
body_start = start + len("<script>\n")
end = html.index("\n</script>", body_start)

inline = data.replace("</script", "<\\/script")
if not inline.endswith("\n"):
    inline += "\n"
out = html[:body_start] + inline + html[end:]

if "</script" in inline.replace("<\\/script", ""):
    sys.exit("unescaped </script> would break the inline data block")
if out == html:
    print("index.html already in sync")
else:
    html_path.write_text(out, encoding="utf-8")
    print(f"synced {data_path.name} -> index.html ({len(out)/1024:.1f} KB)")
