"""生成资产示例：WEB-ERP-PRODUCT-001 新增商品。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/erp/product_add.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

使用的 element_id:
    product.add_button / product.name_input / product.price_input
    product.stock_input / product.save_button / product.search_input

Assertion 列表:
    1. 页面出现「保存成功」提示
    2. 商品列表可查询到新增商品
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import unique_product
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-ERP-PRODUCT-001"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "product.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_add_product(page: Page):
    product = unique_product()

    # 步骤1 进入商品管理
    page.goto(BASE_URL)

    # 步骤2 点击新增商品
    resolver.locator(page, "product.add_button", CASE_ID, "Step 2").click()

    # 步骤3 输入商品名称
    resolver.locator(page, "product.name_input", CASE_ID, "Step 3").fill(product["name"])

    # 步骤4 输入价格
    resolver.locator(page, "product.price_input", CASE_ID, "Step 4").fill(product["price"])

    # 步骤5 输入库存
    resolver.locator(page, "product.stock_input", CASE_ID, "Step 5").fill(product["stock"])

    # 步骤6 点击保存
    resolver.locator(page, "product.save_button", CASE_ID, "Step 6").click()

    # 预期1 保存成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 预期2 商品列表中可以查询到刚刚新增的商品
    resolver.locator(page, "product.search_input", CASE_ID, "Expect 2").fill(product["name"])
    expect(page.get_by_text(product["name"])).to_be_visible()
