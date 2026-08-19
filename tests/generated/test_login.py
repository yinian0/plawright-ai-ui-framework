"""生成资产示例：WEB-AUTH-LOGIN-001 登录系统。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/auth/login.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

说明：本用例验证登录流程本身，开始前清除已有登录态；
其他业务用例均通过 conftest.py 注入的 init script 免登录执行。

使用的 element_id:
    auth.username_input / auth.password_input / auth.login_button

Assertion 列表:
    1. 登录成功跳转到首页（index.html）
    2. 页面右上角显示当前登录用户 admin，且首页内容已加载
"""

import re
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import load_test_data
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-AUTH-LOGIN-001"
LOGIN_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "login.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_login(page: Page):
    account = load_test_data("auth")

    # 步骤1 打开登录页（先清除已有登录态，本用例验证登录流程本身）
    page.goto(LOGIN_URL)
    page.evaluate("localStorage.removeItem('erp_session')")
    page.reload()

    # 步骤2 输入账号
    resolver.locator(page, "auth.username_input", CASE_ID, "Step 2").fill(account["username"])

    # 步骤3 输入密码
    resolver.locator(page, "auth.password_input", CASE_ID, "Step 3").fill(account["password"])

    # 步骤4 点击登录
    resolver.locator(page, "auth.login_button", CASE_ID, "Step 4").click()

    # 预期1 登录成功，跳转到首页（dashboard）
    expect(page).to_have_url(re.compile(r"index\.html"))

    # 预期2 页面右上角显示当前登录用户 admin，且首页内容已加载
    expect(page.get_by_text("admin", exact=True)).to_be_visible()
    expect(page.get_by_text("待办事项")).to_be_visible()
