import os, time, random
import pytest
from ui.pages.auth_page import AuthPage

BASE_UI = os.getenv("BASE_UI", "http://localhost:3000")

@pytest.mark.smoke
def test_user_registration_and_login(page):
    auth = AuthPage(page)
    auth.goto_register(BASE_UI)
    # Генерируем уникальный email
    email = f"user{int(time.time())}{random.randint(100,999)}@test.local"
    auth.register(name="Test User", email=email, password="P@ssw0rd!")
    auth.expect_logged_in()
    # Выходим и проверяем логин (если есть кнопка logout — опционально)
    page.get_by_role("button", name="Logout").click(timeout=2000)
    auth.goto_login(BASE_UI)
    auth.login(email=email, password="P@ssw0rd!")
    auth.expect_logged_in()
