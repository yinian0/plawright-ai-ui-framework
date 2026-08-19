"""生成资产示例：WEB-CRM-CUSTOMER-002 编辑客户。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/crm/customer_edit.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

使用的 element_id:
    customer.edit_button / customer.mobile_input / customer.save_button

Assertion 列表:
    1. 页面出现「保存成功」提示
    2. 列表中该客户手机号为修改后的手机号
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import unique_customer
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-CRM-CUSTOMER-002"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "customer.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_edit_customer(page: Page):
    new_mobile = unique_customer()["mobile"]

    # 步骤1 进入客户管理
    page.goto(BASE_URL)

    # 步骤2 点击客户「示例客户」的编辑
    resolver.locator(page, "customer.edit_button", CASE_ID, "Step 2").click()

    # 步骤3 修改手机号
    resolver.locator(page, "customer.mobile_input", CASE_ID, "Step 3").fill(new_mobile)

    # 步骤4 点击保存
    resolver.locator(page, "customer.save_button", CASE_ID, "Step 4").click()

    # 预期1 保存成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 预期2 列表中该客户手机号为修改后的手机号
    expect(page.get_by_text(new_mobile)).to_be_visible()
