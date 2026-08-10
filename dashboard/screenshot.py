#!/usr/bin/env python3
"""Take demo screenshots (full board + AI modal) with Playwright (chromium-1228).
Prereq: python3 screenshot.py while mock_server.py runs on :8892."""
import os
from urllib.parse import quote
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
URL = "http://127.0.0.1:8892/demo.html"
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(URL)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=os.path.join(ASSETS, "screenshot.png"), full_page=True)
    print("saved assets/screenshot.png")

    pg2 = b.new_page(viewport={"width": 1440, "height": 900})
    pg2.goto(URL + "?ai=" + quote("work/weather-dashboard"))
    pg2.wait_for_timeout(2800)
    pg2.screenshot(path=os.path.join(ASSETS, "screenshot-modal.png"))
    print("saved assets/screenshot-modal.png")
    b.close()