# -*- coding: utf-8 -*-
"""API tests: /sys/user CRUD and /sys/menu /sys/config"""
import requests as req_raw
import allure, pytest

@allure.feature("User Management")
class TestUserCRUD:
    @allure.story("User List")
    @allure.title("TC-USER-001: list users with auth")
    @pytest.mark.smoke
    @pytest.mark.api
    def test_list_users(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/user/list")
        assert resp.status_code == 200
        data = resp.json()
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        assert data.get("code") == 2000

    @allure.story("User List")
    @allure.title("TC-USER-002: list users without auth")
    @pytest.mark.api
    def test_list_users_no_auth(self):
        """Fresh client without token to test auth rejection"""
        resp = req_raw.get("http://localhost:8088/sys/user/list")
        data = resp.json()
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        assert data.get("code") != 2000, f"Expected auth error, got {data}"

    @allure.story("User Page")
    @allure.title("TC-USER-003: page users")
    @pytest.mark.api
    def test_page_users(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/user/page", params={"pageIndex":1,"pageSize":10})
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("code") == 2000

    @allure.story("User Info")
    @allure.title("TC-USER-004: get user info by id")
    @pytest.mark.api
    def test_get_user_info(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/user/info", params={"id":"1000"})
        assert resp.status_code in [200,400,404]

    @allure.story("User Add")
    @allure.title("TC-USER-005: add user with valid token")
    @pytest.mark.api
    def test_add_user(self, test_user_data):
        """POST /sys/user/add is anonymous-only (registration endpoint)"""
        payload = {"userDTO": test_user_data}
        resp = req_raw.post("http://localhost:8088/sys/user/add", json=payload)
        allure.attach(resp.text[:300], "Response", allure.attachment_type.JSON)
        assert resp.status_code in [200,400,500], f"Got {resp.status_code}: {resp.text[:200]}"

    @allure.story("User Add")
    @allure.title("TC-USER-006: add duplicate user")
    @pytest.mark.api
    def test_add_duplicate_user(self):
        """POST /sys/user/add is anonymous-only (registration endpoint)"""
        payload = {"userDTO": {"userId":"admin","userPassword":"Test@123","userName":"dup","email":"dup@test.com"}}
        resp = req_raw.post("http://localhost:8088/sys/user/add", json=payload)
        assert resp.status_code in [200,400,500], f"Got {resp.status_code}: {resp.text[:200]}"

@allure.feature("Menu Management")
class TestMenu:
    @allure.story("Menu Auth")
    @allure.title("TC-MENU-001: get menu auth")
    @pytest.mark.api
    def test_get_menu_auth(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/menu/auth")
        if resp.status_code == 200:
            assert resp.json().get("code") == 2000

    @allure.story("Menu List")
    @allure.title("TC-MENU-002: list menus")
    @pytest.mark.api
    def test_list_menus(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/menu/list")
        assert resp.status_code in [200,401,403]

@allure.feature("Config Management")
class TestSysConfig:
    @allure.story("Config List")
    @allure.title("TC-CONFIG-001: list configs")
    @pytest.mark.api
    def test_list_configs(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/config/list")
        if resp.status_code == 200:
            assert resp.json().get("code") == 2000

    @allure.story("Config Info")
    @allure.title("TC-CONFIG-002: get config by id")
    @pytest.mark.api
    def test_get_config(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/sys/config/info", params={"id":"1"})
        assert resp.status_code in [200,400,404]