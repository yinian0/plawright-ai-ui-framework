"""生成资产示例：WEB-ERP-ORDER-001 新建订单。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/erp/order_create.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

业务闭环：串联 客户（示例客户）+ 商品（示例商品）→ 订单。

使用的 element_id:
    order.add_button / order.customer_select / order.product_select
    order.quantity_input / order.save_button

Assertion 列表:
    1. 页面出现「保存成功」提示
    2. 订单列表出现数量为 5 的新订单
    3. 列表中「待审核」订单由 1 条变为 2 条（新订单状态为待审核）
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-ERP-ORDER-001"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "order.html").as_uri()

SEED_CUSTOMER = "示例客户"
SEED_PRODUCT = "示例商品"
QUANTITY = "5"

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_create_order(page: Page):
    # 步骤1 进入订单管理
    page.goto(BASE_URL)

    # 步骤2 点击新建订单
    resolver.locator(page, "order.add_button", CASE_ID, "Step 2").click()

    # 步骤3 选择客户「示例客户」
    resolver.locator(page, "order.customer_select", CASE_ID, "Step 3").select_option(label=SEED_CUSTOMER)

    # 步骤4 选择商品「示例商品」
    resolver.locator(page, "order.product_select", CASE_ID, "Step 4").select_option(label=SEED_PRODUCT)

    # 步骤5 输入数量 5
    resolver.locator(page, "order.quantity_input", CASE_ID, "Step 5").fill(QUANTITY)

    # 步骤6 点击保存
    resolver.locator(page, "order.save_button", CASE_ID, "Step 6").click()

    # 预期1 保存成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 预期2 订单列表中出现数量为 5 的新订单
    expect(page.get_by_role("cell", name=QUANTITY, exact=True)).to_be_visible()

    # 预期3 新订单状态为「待审核」（种子 1 条 + 新建 1 条 = 2 条待审核）
    expect(page.get_by_text("待审核")).to_have_count(2)
