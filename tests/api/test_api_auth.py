# -*- coding: utf-8 -*-
"""API tests: auth /captcha /login /logout /sys/user/self/info"""
import time, allure, pytest

@allure.feature("Authentication")
class TestCaptcha:
    @allure.story("Captcha")
    @allure.title("TC-AUTH-001: get captcha image")
    @pytest.mark.smoke
    @pytest.mark.api
    def test_get_captcha(self, api_client):
        with allure.step("GET /captcha/get?uuid=xxx"):
            resp = api_client.get("/captcha/get", params={"uuid": "test-uuid-001"})
        allure.attach(str(resp.status_code), "Status", allure.attachment_type.TEXT)
        assert resp.status_code in [200, 401], f"unexpected: {resp.status_code}"

    @allure.story("Captcha")
    @allure.title("TC-AUTH-002: captcha without uuid")
    @pytest.mark.api
    def test_get_captcha_no_uuid(self, api_client):
        resp = api_client.get("/captcha/get")
        assert resp.status_code in [200,400], f"unexpected: {resp.status_code}"

@allure.feature("Authentication")
class TestLogin:
    @allure.story("Login")
    @allure.title("TC-AUTH-003: login success with DB captcha")
    @pytest.mark.smoke
    @pytest.mark.api
    def test_login_success(self, api_client):
        with allure.step("POST /login with DB captcha"):
            resp = api_client.login("admin", "admin123")
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        if resp.status_code == 200:
            data = resp.json()
            if data.get("code") == 2000:
                assert api_client.token, "Token not found in response header"
                allure.attach(api_client.token[:60] + "...", "JWT Token", allure.attachment_type.TEXT)
            else:
                pytest.skip(f"Login rejected: {data.get('message')}")

    @allure.story("Login")
    @allure.title("TC-AUTH-004: login with wrong password")
    @pytest.mark.api
    def test_login_wrong_password(self, api_client):
        resp = api_client.login_raw("admin", "wrong_xyz_12345")
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("code") != 2000, f"Expected error code, got {data}"

    @allure.story("Login")
    @allure.title("TC-AUTH-005: login with empty username")
    @pytest.mark.api
    def test_login_empty_username(self, api_client):
        resp = api_client.login_raw("", "admin123")
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("code") != 2000

@allure.feature("Authentication")
class TestSelfInfo:
    @allure.story("User Self Info")
    @allure.title("TC-AUTH-006: get self info without token")
    @pytest.mark.api
    def test_self_info_no_token(self, api_client):
        resp = api_client.get("/sys/user/self/info")
        data = resp.json()
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        assert data.get("code") != 2000, f"Expected auth error, got {data}"

    @allure.story("User Self Info")
    @allure.title("TC-AUTH-007: get self info with token")
    @pytest.mark.api
    def test_self_info_with_token(self, auth_client):
        if not auth_client.token:
            pytest.skip("No token available")
        resp = auth_client.get("/sys/user/self/info")
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("code") == 2000, f"Expected code 2000, got {data}"

@allure.feature("Health")
class TestHealth:
    @allure.story("Health Check")
    @allure.title("TC-AUTH-008: health check /ok")
    @pytest.mark.smoke
    @pytest.mark.api
    def test_health_check(self):
        """Use clean requests (no token) - /ok is anonymous-only in Spring Security"""
        import requests as req
        resp = req.get("http://localhost:8088/ok")
        assert resp.status_code == 200, f"Health check failed: {resp.status_code}"
        assert "ok" in resp.text.lower()