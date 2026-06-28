# -*- coding: utf-8 -*-
"""devops-platform test conftest with DB-backed captcha support"""
import os, time, allure, pytest, requests
import pymysql
from faker import Faker

BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:8088")
FRONTEND_URL = os.environ.get("FRONTEND_URL", "http://localhost:8099")
TEST_USERNAME = os.environ.get("TEST_USERNAME", "admin")
TEST_PASSWORD = os.environ.get("TEST_PASSWORD", "admin123")
DB_HOST = os.environ.get("MYSQL_HOST", "localhost")
DB_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
DB_NAME = os.environ.get("MYSQL_DB", "devops-platform")
DB_USER = os.environ.get("MYSQL_USER", "root")
DB_PASS = os.environ.get("MYSQL_PASSWORD", "qth1375434431")

fake = Faker("zh_CN")

class APIClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None
    def _headers(self):
        h = {"Content-Type": "application/json"}
        if self.token: h["authorization"] = self.token
        return h
    def _url(self, path): return f"{self.base_url}{path}"
    def get(self, path, params=None, **kw):
        return self.session.get(self._url(path), params=params, headers=self._headers(), **kw)
    def post(self, path, data=None, **kw):
        return self.session.post(self._url(path), json=data, headers=self._headers(), **kw)
    def put(self, path, data=None, **kw):
        return self.session.put(self._url(path), json=data, headers=self._headers(), **kw)
    def delete(self, path, data=None, **kw):
        return self.session.delete(self._url(path), json=data, headers=self._headers(), **kw)

    def get_db(self):
        return pymysql.connect(host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASS, database=DB_NAME, charset="utf8mb4")

    def _get_captcha_code(self, uuid):
        db = self.get_db()
        try:
            with db.cursor() as cur:
                cur.execute("SELECT code FROM sys_captcha WHERE uuid = %s", (uuid,))
                row = cur.fetchone()
                return row[0] if row else None
        finally:
            db.close()

    def login(self, username=TEST_USERNAME, password=TEST_PASSWORD):
        """完整登录流程：获取验证码 → 读DB → 登录"""
        uuid = fake.uuid4()
        with allure.step("1. Get captcha"):
            resp = self.get("/captcha/get", params={"uuid": uuid})
            allure.attach(str(resp.status_code), "captcha_status", allure.attachment_type.TEXT)
        time.sleep(0.5)
        code = self._get_captcha_code(uuid)
        if not code:
            with allure.step("Captcha NOT found in DB - trying without"):
                code = "0000"
        with allure.step(f"2. Login with captcha code={code}"):
            resp = self.post("/login", data={
                "userId": username, "userPassword": password,
                "uuid": uuid, "code": code
            })
        if resp.status_code == 200:
            token = resp.headers.get("authorization", "")
            if token:
                self.token = token
                allure.attach(token[:50] + "...", "Token", allure.attachment_type.TEXT)
        allure.attach(resp.text[:400], "Login Response", allure.attachment_type.JSON)
        return resp

    def login_raw(self, username, password):
        """不验证码的登录（仅用于测试错误场景）"""
        resp = self.post("/login", data={"userId":username,"userPassword":password,"uuid":"x","code":"x"})
        if resp.status_code == 200:
            self.token = resp.headers.get("authorization","")
        return resp

@pytest.fixture(scope="session")
def api_client(): return APIClient()

@pytest.fixture(scope="session")
def auth_client(api_client):
    with allure.step("完整登录流程"):
        api_client.login(TEST_USERNAME, TEST_PASSWORD)
    return api_client

@pytest.fixture
def test_user_data():
    return {"userId":f"test_{fake.user_name()}_{int(time.time())}","userPassword":"Test@123","name":fake.name(),"email":fake.email()}