# WEB-CRM-CUSTOMER-002 编辑客户

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-CRM-CUSTOMER-002 |
| 模块 | CRM |
| 用例名称 | 编辑客户（修改手机号） |
| 优先级 | P0（主流程） |
| 标记 | smoke, regression |

## 前置条件

销售人员已经登录系统，并拥有客户管理权限；
客户列表中已存在客户「示例客户」。
（demo 环境：登录态由 fixtures/auth.py 以 init script 注入；页面首次加载自动写入种子客户「示例客户 / 13900000000」）

## 测试数据

新手机号由 `helpers/data_factory.unique_customer()` 生成，保证可重复执行。

## 步骤

1. 进入客户管理
2. 点击客户「示例客户」的编辑
3. 修改手机号
4. 点击保存

## 预期结果

1. 保存成功（页面出现「保存成功」提示）
2. 客户列表中该客户的手机号为修改后的手机号

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 编辑 | customer.edit_button |
| 3 | 手机号 | customer.mobile_input |
| 4 | 保存 | customer.save_button |
