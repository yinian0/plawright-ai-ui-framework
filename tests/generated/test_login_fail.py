"""生成资产示例：WEB-AUTH-LOGIN-002 错误密码登录。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/auth/login_fail.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

使用的 element_id:
    auth.username_input / auth.password_input / auth.login_button

Assertion 列表:
    1. 页面提示「账号或密码错误」
    2. 停留在登录页，未跳转
"""

import re
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import load_test_data
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-AUTH-LOGIN-002"
LOGIN_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "login.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_login_wrong_password(page: Page):
    account = load_test_data("auth")

    # 步骤1 打开登录页（清除已有登录态，本用例验证登录失败流程）
    page.goto(LOGIN_URL)
    page.evaluate("localStorage.removeItem('erp_session')")
    page.reload()

    # 步骤2 输入账号
    resolver.locator(page, "auth.username_input", CASE_ID, "Step 2").fill(account["username"])

    # 步骤3 输入错误密码
    resolver.locator(page, "auth.password_input", CASE_ID, "Step 3").fill("wrong_password")

    # 步骤4 点击登录
    resolver.locator(page, "auth.login_button", CASE_ID, "Step 4").click()

    # 预期1 页面提示「账号或密码错误」
    expect(page.get_by_text("账号或密码错误")).to_be_visible()

    # 预期2 停留在登录页，未跳转
    expect(page).to_have_url(re.compile(r"login\.html"))
