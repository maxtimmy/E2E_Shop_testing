import os
import pytest
from ui.pages.returns_page import ReturnsPage

BASE_UI = os.getenv("BASE_UI", "http://localhost:3000")

@pytest.mark.smoke
def test_request_return(page):
    returns = ReturnsPage(page)
    returns.goto(BASE_UI)
    returns.create_return(order_id="101", reason="damaged")
    returns.expect_success()
