# -*- coding: utf-8 -*-
"""API tests: project / pipeline / machine / middleware"""
import allure, pytest

@allure.feature("Project Management")
class TestProject:
    @allure.story("Project List")
    @allure.title("TC-PROJ-001: list projects")
    @pytest.mark.smoke
    @pytest.mark.api
    def test_list_projects(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/project/list")
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("code") == 2000

    @allure.story("Project Page")
    @allure.title("TC-PROJ-002: page projects")
    @pytest.mark.api
    def test_page_projects(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/project/page", params={"pageIndex":1,"pageSize":10})
        assert resp.status_code == 200

@allure.feature("Pipeline Management")
class TestPipeline:
    @allure.story("Pipeline List")
    @allure.title("TC-PIPE-001: list pipelines")
    @pytest.mark.api
    def test_list_pipelines(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/app/pipeline/list")
        allure.attach(resp.text[:300], "Pipeline Response", allure.attachment_type.JSON)
        assert resp.status_code in [200,401,403]

    @allure.story("Pipeline Page")
    @allure.title("TC-PIPE-002: page pipelines")
    @pytest.mark.api
    def test_page_pipelines(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/app/pipeline/page", params={"pageIndex":1,"pageSize":10})
        assert resp.status_code in [200,401]

@allure.feature("Machine Management")
class TestMachine:
    @allure.story("Machine List")
    @allure.title("TC-MACH-001: list machines")
    @pytest.mark.api
    def test_list_machines(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/app/machine/list")
        assert resp.status_code in [200,401]

    @allure.story("Machine Group List")
    @allure.title("TC-MACH-002: list machine groups")
    @pytest.mark.api
    def test_list_machine_groups(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/machine/group/list")
        assert resp.status_code in [200,401]

@allure.feature("Middleware")
class TestMiddleware:
    @allure.story("Jenkins List")
    @allure.title("TC-MID-001: list jenkins instances")
    @pytest.mark.api
    def test_list_jenkins(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/middleware/jenkins/list")
        assert resp.status_code in [200,401]

    @allure.story("MinIO List")
    @allure.title("TC-MID-002: list minio instances")
    @pytest.mark.api
    def test_list_minio(self, auth_client):
        if not auth_client.token: pytest.skip("No token")
        resp = auth_client.get("/middleware/minio/list")
        assert resp.status_code in [200,401]