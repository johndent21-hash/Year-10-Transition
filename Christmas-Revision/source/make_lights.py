# -*- coding: utf-8 -*-
"""Render the fairy-light strip once to assets/lights.png.

Drawn as vector art on every page, the lights added about 25 KB per page to the
PDF. As one small PNG that Chromium stores once and reuses, they cost about 7 KB
in total.   python3 make_lights.py
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

import art

HERE = Path(__file__).resolve().parent
JS = r"""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 73 } });
  await p.goto('file://' + process.argv[2]);
  await p.locator('svg.lights').screenshot({ path: process.argv[3] });
  await b.close();
})();
"""

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    (tmp / "lights.html").write_text(
        "<html><body style='margin:0;background:#fff'><style>svg.lights{width:1600px;height:72.4px;"
        "display:block}</style>" + art.lights() + "</body></html>", encoding="utf-8")
    (tmp / "shot.js").write_text(JS, encoding="utf-8")
    subprocess.run(["node", str(tmp / "shot.js"), str(tmp / "lights.html"), str(tmp / "raw.png")],
                   check=True, cwd=HERE)
    im = Image.open(tmp / "raw.png").convert("RGB")
    q = im.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = HERE / "assets" / "lights.png"
    q.save(out, optimize=True)
    print(f"wrote {out} ({out.stat().st_size / 1024:.1f} KB, {im.size[0]}x{im.size[1]} px)")
