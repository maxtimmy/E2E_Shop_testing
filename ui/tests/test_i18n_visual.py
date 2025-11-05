import os
import pytest
from playwright.sync_api import Page, expect

BASE_UI = os.getenv("BASE_UI", "http://localhost:3000")

@pytest.mark.i18n
@pytest.mark.visual
def test_header_visual_snapshot(page: Page, snapshot_assertion):
    page.goto(BASE_UI)
    page.wait_for_load_state("networkidle")
    # Снимок шапки
    header = page.locator("header")
    image = header.screenshot()
    snapshot_assertion(image, "header.png")
