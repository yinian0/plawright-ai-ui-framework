# WEB-CRM-CUSTOMER-001 新增客户

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-CRM-CUSTOMER-001 |
| 模块 | CRM |
| 用例名称 | 新增客户 |
| 优先级 | P0（主流程） |
| 标记 | smoke, regression |

## 前置条件

销售人员已经登录系统，并拥有客户管理权限。
（demo 环境：登录态由 fixtures/auth.py 以 init script 注入，免登录执行）

## 测试数据

由 `helpers/data_factory.unique_customer()` 生成带时间戳的唯一客户名称与手机号，
基础数据见 `test-data/crm_customer.json`。

## 步骤

1. 进入客户管理
2. 点击新增客户
3. 输入客户名称
4. 输入手机号
5. 点击保存

## 预期结果

1. 保存成功（页面出现「保存成功」提示）
2. 客户列表中可以查询到刚刚新增的客户

## 元素映射（生成时由 ui-test-generator 填充）

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 新增客户 | customer.add_button |
| 3 | 客户名称 | customer.name_input |
| 4 | 手机号 | customer.mobile_input |
| 5 | 保存 | customer.save_button |
| 预期2 | 客户查询 | customer.search_input |
