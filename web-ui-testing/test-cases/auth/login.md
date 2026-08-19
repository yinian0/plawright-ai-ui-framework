# WEB-AUTH-LOGIN-001 登录系统

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-AUTH-LOGIN-001 |
| 模块 | AUTH |
| 用例名称 | 登录系统 |
| 优先级 | P0（主流程） |
| 标记 | smoke, regression |

## 前置条件

测试账号已存在：admin / 123456（见 `test-data/auth.json`）。
本用例验证登录流程本身，执行前先清除已有登录态。

## 步骤

1. 打开登录页
2. 输入账号
3. 输入密码
4. 点击登录

## 预期结果

1. 登录成功，跳转到首页（dashboard）
2. 页面右上角显示当前登录用户 admin

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 账号 | auth.username_input |
| 3 | 密码 | auth.password_input |
| 4 | 登录 | auth.login_button |
