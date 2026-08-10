#!/usr/bin/env python3
"""Build demo.html: inject MOCK data into template.html (no scan needed)."""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
from mock import MOCK

tpl = open(os.path.join(BASE, "template.html")).read()
html = tpl.replace("__DATA__", json.dumps(MOCK, ensure_ascii=False) + ";\nwindow.DEMO_OWNERS = ['demo-user']")
html = html.replace("$(WORK_LABEL)", "this workspace (demo)")
out = os.path.join(BASE, "demo.html")
open(out, "w").write(html)
print(f"Wrote {out} ({len(MOCK)} mock projects)")