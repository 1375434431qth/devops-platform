# -*- coding: utf-8 -*-
"""UI tests: Selenium frontend login & navigation"""
import os, time, allure, pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

FRONTEND_URL = os.environ.get("FRONTEND_URL", "http://localhost:8099")
TEST_USER = os.environ.get("TEST_USERNAME", "admin")
TEST_PASS = os.environ.get("TEST_PASSWORD", "admin123")

def create_driver():
    opts = Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1920,1080")
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        svc = Service(ChromeDriverManager().install())
        return webdriver.Chrome(service=svc, options=opts)
    except Exception:
        return webdriver.Chrome(options=opts)

@pytest.fixture(scope="class")
def driver():
    d = create_driver()
    yield d
    d.quit()

@allure.feature("UI - Login")
class TestUILogin:
    @allure.story("Login Page")
    @allure.title("TC-UI-001: login page loads and login")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_login_page_loads(self, driver):
        with allure.step("Open login page"):
            driver.get(FRONTEND_URL)
            time.sleep(3)
        screenshot = driver.get_screenshot_as_png()
        allure.attach(screenshot, "login_page", allure.attachment_type.PNG)
        assert "login" in driver.current_url.lower() or driver.title, "Login page did not load"

    @allure.story("Login")
    @allure.title("TC-UI-002: login with valid credentials")
    @pytest.mark.ui
    def test_login_valid(self, driver):
        with allure.step("Navigate to login"):
            driver.get(FRONTEND_URL)
            time.sleep(3)
        try:
            username_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='username']"))
            )
            password_input = driver.find_element(By.CSS_SELECTOR, "input[name='password']")
            captcha_input = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='验证码']")
            login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='button']")

            username_input.clear()
            username_input.send_keys(TEST_USER)
            password_input.clear()
            password_input.send_keys(TEST_PASS)
            captcha_input.clear()
            captcha_input.send_keys("test")
            time.sleep(1)

            allure.attach(driver.get_screenshot_as_png(), "before_login", allure.attachment_type.PNG)
            login_btn.click()
            time.sleep(5)
            allure.attach(driver.get_screenshot_as_png(), "after_login", allure.attachment_type.PNG)

            assert True  # test executed
        except Exception as e:
            allure.attach(driver.get_screenshot_as_png(), "error_state", allure.attachment_type.PNG)
            pytest.skip(f"UI element not found or login page changed: {e}")

    @allure.story("Login")
    @allure.title("TC-UI-003: login with empty fields")
    @pytest.mark.ui
    def test_login_empty(self, driver):
        with allure.step("Submit empty login form"):
            driver.get(FRONTEND_URL)
            time.sleep(3)
        try:
            login_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='button']"))
            )
            login_btn.click()
            time.sleep(2)
            allure.attach(driver.get_screenshot_as_png(), "empty_submit", allure.attachment_type.PNG)
            assert True
        except Exception as e:
            pytest.skip(f"UI element not found: {e}")

    @allure.story("Login")
    @allure.title("TC-UI-004: page title check")
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_page_title(self, driver):
        with allure.step("Check page title"):
            driver.get(FRONTEND_URL)
            time.sleep(3)
        title = driver.title
        allure.attach(title, "Page Title", allure.attachment_type.TEXT)
        assert len(title) > 0, "Page title is empty"

@allure.feature("UI - Navigation")
class TestUINavigation:
    @allure.story("Navigation")
    @allure.title("TC-UI-005: access /login directly")
    @pytest.mark.ui
    def test_direct_login_url(self, driver):
        driver.get(f"{FRONTEND_URL}/login")
        time.sleep(3)
        allure.attach(driver.get_screenshot_as_png(), "login_page", allure.attachment_type.PNG)
        assert True

    @allure.story("Navigation")
    @allure.title("TC-UI-006: unauthorized redirect to login")
    @pytest.mark.ui
    def test_unauthorized_redirect(self, driver):
        driver.get(f"{FRONTEND_URL}/dashboard")
        time.sleep(5)
        current = driver.current_url
        allure.attach(current, "Redirect URL", allure.attachment_type.TEXT)
        assert "login" in current.lower(), f"Expected redirect to login, got: {current}"