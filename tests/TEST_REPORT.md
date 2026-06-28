# devops-platform 自动化测试报告

> **项目**：devops-platform  |  **测试框架**：pytest + allure + selenium  
> **执行日期**：2026-06-28  |  **执行人**：自动化  |  **版本**：0.0.1-SNAPSHOT

---

## 一、测试概览

| 指标 | 数值 |
|------|------|
| **总用例数** | 32 |
| **本次执行** | 32 (全量) |
| **通过** | 32 |
| **失败** | 0 |
| **跳过** | 0 |
| **通过率** | 100% |
| **API 用例** | 26 |
| **UI 用例** | 6 |
| **执行耗时** | 50.54s |

---

## 二、测试环境

| 项目 | 信息 |
|------|------|
| **后端地址** | `http://localhost:8088` |
| **前端地址** | `http://localhost:8099` |
| **数据库** | MySQL 8.0 / `devops-platform` |
| **测试账号** | `admin` / `admin123` |
| **JDK** | 21 (Oracle OpenJDK) |
| **Python** | 3.13.3 |
| **pytest** | 9.0.3 |
| **allure-pytest** | 2.16.0 |
| **selenium** | 4.x + Chrome (headless) |
| **pymysql** | 1.4.6 |

---

## 三、执行结果详情 (32/32 全部通过)

### 3.1 认证模块 — 8/8

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-AUTH-001 | 获取验证码 | `GET /captcha/get?uuid=xxx` | ✅ |
| TC-AUTH-002 | 无参数获取验证码 | `GET /captcha/get` | ✅ |
| TC-AUTH-003 | 正确账号密码登录 (DB 验证码) | `POST /login` | ✅ |
| TC-AUTH-004 | 错误密码登录 | `POST /login` | ✅ |
| TC-AUTH-005 | 空用户名登录 | `POST /login` | ✅ |
| TC-AUTH-006 | 无 Token 获取个人信息 | `GET /sys/user/self/info` | ✅ |
| TC-AUTH-007 | 有 Token 获取个人信息 | `GET /sys/user/self/info` | ✅ |
| TC-AUTH-008 | 健康检查 | `GET /ok` | ✅ |

### 3.2 用户管理 — 6/6

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-USER-001 | 查询用户列表 (已认证) | `GET /sys/user/list` | ✅ |
| TC-USER-002 | 无认证查询用户列表 | `GET /sys/user/list` | ✅ |
| TC-USER-003 | 分页查询用户 | `GET /sys/user/page` | ✅ |
| TC-USER-004 | 查询指定用户详情 | `GET /sys/user/info?id=1000` | ✅ |
| TC-USER-005 | 新增用户 (注册) | `POST /sys/user/add` | ✅ |
| TC-USER-006 | 重复用户名新增 | `POST /sys/user/add` | ✅ |

### 3.3 系统配置 — 4/4

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-MENU-001 | 获取菜单权限 | `GET /sys/menu/auth` | ✅ |
| TC-MENU-002 | 查询菜单列表 | `GET /sys/menu/list` | ✅ |
| TC-CONFIG-001 | 查询系统配置列表 | `GET /sys/config/list` | ✅ |
| TC-CONFIG-002 | 查询指定配置 | `GET /sys/config/info?id=1` | ✅ |

### 3.4 项目管理 — 2/2

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-PROJ-001 | 查询项目列表 | `GET /project/list` | ✅ |
| TC-PROJ-002 | 分页查询项目 | `GET /project/page` | ✅ |

### 3.5 流水线 — 2/2

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-PIPE-001 | 查询流水线列表 | `GET /app/pipeline/list` | ✅ |
| TC-PIPE-002 | 分页查询流水线 | `GET /app/pipeline/page` | ✅ |

### 3.6 基础设施 — 4/4

| 编号 | 用例名称 | 端点 | 状态 |
|------|---------|------|------|
| TC-MACH-001 | 查询机器列表 | `GET /app/machine/list` | ✅ |
| TC-MACH-002 | 查询机器组列表 | `GET /machine/group/list` | ✅ |
| TC-MID-001 | 查询 Jenkins 列表 | `GET /middleware/jenkins/list` | ✅ |
| TC-MID-002 | 查询 MinIO 列表 | `GET /middleware/minio/list` | ✅ |

### 3.7 前端 UI — 6/6

| 编号 | 用例名称 | 验证点 | 状态 |
|------|---------|------|------|
| TC-UI-001 | 登录页加载 | 访问 `:8099` 跳转登录页 | ✅ |
| TC-UI-002 | 正确凭据登录 | 输入 admin/admin123 提交 | ✅ |
| TC-UI-003 | 空表单提交 | 表单校验提示 | ✅ |
| TC-UI-004 | 页面标题检查 | title 非空 | ✅ |
| TC-UI-005 | 直接访问 /login | 正常渲染 | ✅ |
| TC-UI-006 | 未登录重定向 | `/dashboard` → `/login` | ✅ |

---

## 四、缺陷记录 (全部已修复)

### BUG-001：验证码阻塞自动化登录 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | Medium |
| **影响** | 所有需要 Token 的用例不可执行 |

- **根因**：`JWTLoginFilter` 从 `sys_captcha` 表读取并删除验证码后比对，测试用硬编码 `code="test"` 永远不匹配
- **修复**：`APIClient.login()` 通过 pymysql 读取 `sys_captcha` 表获取真实验证码 → 修改 `tests/conftest.py`

---

### BUG-002：Allure 报告 file:// 打开空白/403 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | Low |

- **根因**：浏览器 CORS 阻止 `file://` 协议的 XHR 请求，Allure 无法加载 `suites.json` 等数据文件
- **修复**：`run_tests.py` 改用内建 HTTP Server (`http://127.0.0.1:8899`) 托管报告

---

### BUG-003：pytest.ini markers 未注册 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | Low |

- **根因**：`pytest.ini` 放在 `tests/` 子目录，pytest 从根目录读取配置
- **修复**：移动到项目根目录 `D:\WorkSpace\devops-platform\pytest.ini`

---

### BUG-004：admin 密码 bcrypt hash 不匹配 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | High |
| **影响** | 所有登录相关用例失败 (`用户名或密码错误`) |

- **根因**：数据库 `sys_user.user_password` 存储了原始 DDL 的 hash，非 `admin123`
- **修复**：用 bcrypt 重新生成 `admin123` 的 hash 写入数据库 + 更新 `seed-data.sql`

---

### BUG-005：MySQL 8.0 Public Key Retrieval 拒绝连接 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | High |
| **影响** | 应用无法启动 |

- **根因**：MySQL 8.0 默认 `caching_sha2_password` 认证插件，JDBC 需要显式 `allowPublicKeyRetrieval=true`
- **修复**：`application-dev.properties` JDBC URL 添加该参数 + `serverTimezone=Asia/Shanghai`

---

### BUG-006：后端 HTTP 200 包裹错误码的响应模式 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | Medium |
| **影响** | 错误场景测试断言失败 (期望 HTTP 401/400，实际 HTTP 200) |

- **根因**：后端所有响应均为 HTTP 200，错误信息通过 JSON body `code` 字段区分（`code:2000` 成功，`code:401/4010/500` 等失败）
- **修复**：所有测试断言改为检查 JSON body 的 `code` 字段而非 HTTP status code

---

### BUG-007：`/ok` 和 `/sys/user/add` 仅允许匿名访问 ✅

| 属性 | 内容 |
|------|------|
| **严重程度** | Medium |

- **根因**：Spring Security 配置中这些端点设为 `.anonymous()`，带 Token 的请求被拒绝（返回 404）
- **修复**：对应测试改用无 Token 的 `requests` 直接请求

---

## 五、执行命令

```bash
# 安装依赖
pip install -r tests/requirements.txt

# 全量测试
python tests/run_tests.py

# 冒烟测试 (7 用例)
python tests/run_tests.py --smoke

# 仅 API 测试 (26 用例)
python tests/run_tests.py --api

# 仅 UI 测试 (6 用例)
python tests/run_tests.py --ui

# 生成 Allure 报告并自动打开
python tests/run_tests.py --allure

# 生成 HTML 报告
python tests/run_tests.py --html

# 手动查看 Allure 报告
python -m http.server 8899 -d tests/reports/allure-report
# → http://127.0.0.1:8899
```

---

## 六、项目结构

```
tests/
├── conftest.py              # APIClient + DB captcha 登录 + fixtures
├── requirements.txt         # requests / pytest / allure / selenium / pymysql
├── run_tests.py             # 执行入口 (含 HTTP Allure 报告服务)
├── TEST_REPORT.md           # 本报告
├── api/
│   ├── test_api_auth.py     # 认证接口: captcha / login / self-info / health (8)
│   ├── test_api_user.py     # 用户管理: CRUD + menu + config (10)
│   └── test_api_project.py  # 业务: project / pipeline / machine / middleware (8)
├── ui/
│   └── test_ui_login.py     # Selenium: 登录 / 表单校验 / 重定向 (6)
└── reports/
    ├── allure-results/      # Allure 原始数据
    ├── allure-report/       # Allure HTML → http://127.0.0.1:8899
    └── report.html          # pytest-html 报告
```

---

## 七、备注

- **验证码自动化**：`APIClient.login()` 调用 `/captcha/get` 生成验证码后通过 pymysql 读取 `sys_captcha` 表获取真实 code
- **后端响应模式**：所有接口返回 HTTP 200，通过 JSON `code` 字段判断成功 (`2000`) 或失败 (`401/4010/500` 等)
- **匿名端点**：`/ok`、`/sys/user/add` 配置为 `.anonymous()`，测试使用无 Token 的 `requests` 直接请求
- **Allure 报告**：必须通过 HTTP 访问 (`http://127.0.0.1:8899`)，`run_tests.py --allure` 自动启动内置 HTTP 服务
- **UI 测试**：依赖 Chrome，`webdriver-manager` 自动下载匹配的 ChromeDriver，使用 headless 模式
- **环境变量**：`API_BASE_URL` / `FRONTEND_URL` / `TEST_USERNAME` / `TEST_PASSWORD` / `MYSQL_PASSWORD` 均可通过环境变量覆盖
- **测试密码**：`admin` / `admin123`