# WEB-AUTH-LOGIN-002 登录失败提示

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-AUTH-LOGIN-002 |
| 模块 | AUTH |
| 用例名称 | 错误密码登录 |
| 优先级 | P1（负向） |
| 标记 | smoke, regression |

## 前置条件

测试账号已存在：admin / 123456。本用例验证登录失败流程，执行前先清除已有登录态。

## 步骤

1. 打开登录页
2. 输入账号 admin
3. 输入错误密码
4. 点击登录

## 预期结果

1. 页面提示「账号或密码错误」
2. 停留在登录页，未跳转

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 账号 | auth.username_input |
| 3 | 密码 | auth.password_input |
| 4 | 登录 | auth.login_button |
