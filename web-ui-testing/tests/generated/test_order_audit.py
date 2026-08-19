"""生成资产示例：WEB-ERP-ORDER-002 审核订单。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/erp/order_audit.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

使用的 element_id:
    order.audit_button

Assertion 列表:
    1. 页面出现「审核成功」提示
    2. 订单状态变为「已审核」
    3. 列表中不再存在「待审核」订单
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-ERP-ORDER-002"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "order.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_audit_order(page: Page):
    # 步骤1 进入订单管理
    page.goto(BASE_URL)

    # 步骤2 点击待审核订单的审核
    resolver.locator(page, "order.audit_button", CASE_ID, "Step 2").click()

    # 预期1 审核成功
    expect(page.get_by_text("审核成功")).to_be_visible()

    # 预期2 订单状态由「待审核」变为「已审核」
    expect(page.get_by_text("已审核")).to_be_visible()

    # 预期3 列表中不再存在「待审核」订单
    expect(page.get_by_text("待审核")).to_be_hidden()
