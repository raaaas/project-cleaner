#!/usr/bin/env python3
"""Inject audit data into template.html -> index.html"""
import json, os

BASE = os.environ.get("PC_OUT", os.path.join(os.getcwd(), "audit"))
data = json.load(open(os.path.join(BASE, "projects.json")))
tpl = open(os.path.join(BASE, "template.html")).read()
html = tpl.replace("__DATA__", json.dumps(data["repos"], ensure_ascii=False))
html = html.replace("$(WORK_LABEL)", os.environ.get("PC_WORK_LABEL", "this workspace"))
out = os.path.join(BASE, "index.html")
open(out, "w").write(html)
print(f"Wrote {out} ({len(data['repos'])} projects)")