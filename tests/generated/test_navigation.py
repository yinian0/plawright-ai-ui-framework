"""生成资产示例：WEB-COMMON-NAV-001 侧边栏导航与用户菜单。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/common/navigation.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

本用例全部使用 COMMON 公共元素，验证后台外壳（侧边栏分组、顶栏用户菜单）。

使用的 element_id:
    common.nav.basic_group / common.nav.customer
    common.nav.sales_group / common.nav.order
    common.nav.dashboard
    common.topbar.user_menu / common.nav.logout

Assertion 列表:
    1. 依次进入客户管理页、销售订单页、首页
    2. 退出登录后回到登录页
"""

import re
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-COMMON-NAV-001"
INDEX_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "index.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_navigation_and_user_menu(page: Page):
    # 步骤1 进入首页
    page.goto(INDEX_URL)

    # 步骤2 展开基础资料分组，点击客户管理
    resolver.locator(page, "common.nav.basic_group", CASE_ID, "Step 2").click()
    resolver.locator(page, "common.nav.customer", CASE_ID, "Step 2").click()
    expect(page).to_have_url(re.compile(r"customer\.html"))

    # 步骤3 展开销售管理分组，点击销售订单
    resolver.locator(page, "common.nav.sales_group", CASE_ID, "Step 3").click()
    resolver.locator(page, "common.nav.order", CASE_ID, "Step 3").click()
    expect(page).to_have_url(re.compile(r"order\.html"))

    # 步骤4 点击首页
    resolver.locator(page, "common.nav.dashboard", CASE_ID, "Step 4").click()
    expect(page).to_have_url(re.compile(r"index\.html"))

    # 步骤5 点击右上角用户菜单，点击退出登录
    resolver.locator(page, "common.topbar.user_menu", CASE_ID, "Step 5").click()
    resolver.locator(page, "common.nav.logout", CASE_ID, "Step 5").click()
    expect(page).to_have_url(re.compile(r"login\.html"))
