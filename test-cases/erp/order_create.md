# WEB-ERP-ORDER-001 新建订单

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-ERP-ORDER-001 |
| 模块 | ORDER |
| 用例名称 | 新建订单 |
| 优先级 | P0（主流程，业务闭环：客户+商品→订单） |
| 标记 | smoke, regression |

## 前置条件

用户已登录系统（demo 环境：登录态由 fixtures/auth.py 以 init script 注入，免登录执行）；
系统中已存在客户「示例客户」和商品「示例商品」（demo 种子数据）。

## 步骤

1. 进入订单管理
2. 点击新建订单
3. 选择客户「示例客户」
4. 选择商品「示例商品」
5. 输入数量 5
6. 点击保存

## 预期结果

1. 保存成功（页面出现「保存成功」提示）
2. 订单列表中出现新订单，数量为 5，状态为「待审核」

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 新建订单 | order.add_button |
| 3 | 客户 | order.customer_select |
| 4 | 商品 | order.product_select |
| 5 | 数量 | order.quantity_input |
| 6 | 保存 | order.save_button |
