"""生成资产示例：WEB-CRM-CUSTOMER-003 删除客户。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/crm/customer_delete.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

使用的 element_id:
    customer.delete_button / common.dialog.confirm（公共组件）

Assertion 列表:
    1. 页面出现「删除成功」提示
    2. 列表中不再存在该客户
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-CRM-CUSTOMER-003"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "customer.html").as_uri()

SEED_CUSTOMER = "示例客户"

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_delete_customer(page: Page):
    # 步骤1 进入客户管理
    page.goto(BASE_URL)

    # 步骤2 点击客户「示例客户」的删除
    resolver.locator(page, "customer.delete_button", CASE_ID, "Step 2").click()

    # 步骤3 在确认弹窗中点击确认（公共组件元素）
    resolver.locator(page, "common.dialog.confirm", CASE_ID, "Step 3").click()

    # 预期1 删除成功
    expect(page.get_by_text("删除成功")).to_be_visible()

    # 预期2 列表中不再存在该客户
    expect(page.get_by_text(SEED_CUSTOMER)).to_be_hidden()
