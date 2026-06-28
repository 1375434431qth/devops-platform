#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""devops-platform automated test runner"""
import os, sys, subprocess, argparse, http.server, socketserver, threading, webbrowser

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DIR = os.path.join(PROJECT_ROOT, "tests")
REPORT_DIR = os.path.join(TEST_DIR, "reports")
ALLURE_RESULTS = os.path.join(REPORT_DIR, "allure-results")
ALLURE_REPORT = os.path.join(REPORT_DIR, "allure-report")

def serve_report(dir_path, port=8899):
    """Serve allure report via HTTP (file:// breaks CORS/XHR)"""
    os.chdir(dir_path)
    handler = http.server.SimpleHTTPRequestHandler
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}/index.html"
    print(f"\n  Allure report: {url}")
    webbrowser.open(url)
    try:
        thread.join()
    except KeyboardInterrupt:
        pass
    httpd.shutdown()

def run_tests(args_list):
    cmd = [sys.executable, "-m", "pytest"] + args_list
    print(f"\n>>> {' '.join(cmd)}\n")
    return subprocess.run(cmd, cwd=PROJECT_ROOT).returncode

def main():
    parser = argparse.ArgumentParser(description="devops-platform test runner")
    parser.add_argument("--smoke", action="store_true", help="Smoke tests only")
    parser.add_argument("--api", action="store_true", help="API tests only")
    parser.add_argument("--ui", action="store_true", help="UI tests only")
    parser.add_argument("--allure", action="store_true", help="Generate and serve Allure report via HTTP")
    parser.add_argument("--html", action="store_true", help="Generate pytest-html report")
    parser.add_argument("--install", action="store_true", help="Install dependencies")
    parser.add_argument("--port", type=int, default=8899, help="Allure report HTTP port (default: 8899)")
    args = parser.parse_args()

    if args.install:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r",
                        os.path.join(TEST_DIR, "requirements.txt")], cwd=PROJECT_ROOT)
        return

    pytest_args = ["-v", "-s", f"--alluredir={ALLURE_RESULTS}"]

    if args.smoke:
        pytest_args += ["-m", "smoke"]
    elif args.api:
        pytest_args += ["-m", "api", "tests/api/"]
    elif args.ui:
        pytest_args += ["-m", "ui", "tests/ui/"]
    else:
        pytest_args += ["tests/"]

    if args.html:
        html_path = os.path.join(REPORT_DIR, "report.html")
        pytest_args += [f"--html={html_path}", "--self-contained-html"]

    os.makedirs(ALLURE_RESULTS, exist_ok=True)
    code = run_tests(pytest_args)

    if args.allure:
        print("\n  Generating Allure report...")
        subprocess.run(["allure", "generate", ALLURE_RESULTS, "-o", ALLURE_REPORT, "--clean"],
                       cwd=PROJECT_ROOT, shell=True)
        if os.path.exists(os.path.join(ALLURE_REPORT, "index.html")):
            serve_report(ALLURE_REPORT, args.port)
        else:
            # fallback: try allure open
            print("  Trying allure open...")
            subprocess.run(["allure", "open", ALLURE_REPORT], cwd=PROJECT_ROOT, shell=True)

    sys.exit(code)

if __name__ == "__main__":
    main()