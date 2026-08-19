"""生成资产示例：WEB-ERP-CHAIN-001 客户-商品-订单业务闭环。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/erp/business_chain.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

跨模块端到端：先新增客户和商品，再用它们新建订单，
验证订单模块能消费上游模块刚产生的数据。

使用的 element_id:
    customer.add_button / customer.name_input / customer.mobile_input / customer.save_button
    product.add_button / product.name_input / product.price_input / product.stock_input / product.save_button
    order.add_button / order.customer_select / order.product_select / order.quantity_input / order.save_button

Assertion 列表:
    1. 客户新增成功（保存成功提示）
    2. 商品新增成功（保存成功提示）
    3. 订单保存成功，列表出现该客户与商品的订单，数量为 3，状态为「待审核」
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import unique_customer, unique_product
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-ERP-CHAIN-001"
DEMO_DIR = Path(__file__).resolve().parents[2] / "demo-app"
QUANTITY = "3"

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_business_chain(page: Page):
    customer = unique_customer()
    product = unique_product()

    # 步骤1 进入客户管理，新增客户并保存
    page.goto((DEMO_DIR / "customer.html").as_uri())
    resolver.locator(page, "customer.add_button", CASE_ID, "Step 1").click()
    resolver.locator(page, "customer.name_input", CASE_ID, "Step 1").fill(customer["name"])
    resolver.locator(page, "customer.mobile_input", CASE_ID, "Step 1").fill(customer["mobile"])
    resolver.locator(page, "customer.save_button", CASE_ID, "Step 1").click()
    # 预期1 客户新增成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 步骤2 进入商品管理，新增商品并保存
    page.goto((DEMO_DIR / "product.html").as_uri())
    resolver.locator(page, "product.add_button", CASE_ID, "Step 2").click()
    resolver.locator(page, "product.name_input", CASE_ID, "Step 2").fill(product["name"])
    resolver.locator(page, "product.price_input", CASE_ID, "Step 2").fill(product["price"])
    resolver.locator(page, "product.stock_input", CASE_ID, "Step 2").fill(product["stock"])
    resolver.locator(page, "product.save_button", CASE_ID, "Step 2").click()
    # 预期2 商品新增成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 步骤3 进入销售订单，选择刚新增的客户和商品下单
    page.goto((DEMO_DIR / "order.html").as_uri())
    resolver.locator(page, "order.add_button", CASE_ID, "Step 3").click()
    resolver.locator(page, "order.customer_select", CASE_ID, "Step 3").select_option(label=customer["name"])
    resolver.locator(page, "order.product_select", CASE_ID, "Step 3").select_option(label=product["name"])
    resolver.locator(page, "order.quantity_input", CASE_ID, "Step 3").fill(QUANTITY)
    resolver.locator(page, "order.save_button", CASE_ID, "Step 3").click()

    # 预期3 订单保存成功，列表出现该客户与商品的订单，数量 3，状态「待审核」
    expect(page.get_by_text("保存成功")).to_be_visible()
    expect(page.get_by_role("cell", name=customer["name"])).to_be_visible()
    expect(page.get_by_role("cell", name=product["name"])).to_be_visible()
    expect(page.get_by_role("cell", name=QUANTITY, exact=True)).to_be_visible()
    expect(page.get_by_text("待审核")).to_have_count(2)  # 种子订单 + 新订单
