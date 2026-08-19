"""生成资产示例：WEB-CRM-CUSTOMER-001 新增客户。

由 ui-test-generator 依据以下输入生成：
- 测试用例: test-cases/crm/customer_add.md
- 元素库: element-library/ui-elements.csv（仅使用 status=verified 元素）

生成约束（实施方案第九、十一、十八章）：
- 所有页面交互元素必须经 ElementResolver 获取，禁止裸 locator；
- 不得删除业务步骤；预期结果必须转换为 Assertion；
- AI 修复时不得修改本文件中的业务断言。

使用的 element_id:
    customer.add_button / customer.name_input / customer.mobile_input
    customer.save_button / customer.search_input

Assertion 列表:
    1. 页面出现「保存成功」提示
    2. 客户列表可查询到新增客户
"""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from helpers.data_factory import unique_customer
from helpers.element_resolver import ElementResolver

CASE_ID = "WEB-CRM-CUSTOMER-001"
BASE_URL = (Path(__file__).resolve().parents[2] / "demo-app" / "customer.html").as_uri()

resolver = ElementResolver()


@pytest.mark.smoke
@pytest.mark.regression
def test_add_customer(page: Page):
    customer = unique_customer()

    # 步骤1 进入客户管理
    page.goto(BASE_URL)

    # 步骤2 点击新增客户
    resolver.locator(page, "customer.add_button", CASE_ID, "Step 2").click()

    # 步骤3 输入客户名称
    resolver.locator(page, "customer.name_input", CASE_ID, "Step 3").fill(customer["name"])

    # 步骤4 输入手机号
    resolver.locator(page, "customer.mobile_input", CASE_ID, "Step 4").fill(customer["mobile"])

    # 步骤5 点击保存
    resolver.locator(page, "customer.save_button", CASE_ID, "Step 5").click()

    # 预期1 保存成功
    expect(page.get_by_text("保存成功")).to_be_visible()

    # 预期2 客户列表中可以查询到刚刚新增的客户
    resolver.locator(page, "customer.search_input", CASE_ID, "Expect 2").fill(customer["name"])
    expect(page.get_by_text(customer["name"])).to_be_visible()
