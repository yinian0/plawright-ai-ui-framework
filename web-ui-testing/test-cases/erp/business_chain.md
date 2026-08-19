# WEB-ERP-CHAIN-001 业务闭环：新增客户和商品后下单

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-ERP-CHAIN-001 |
| 模块 | ORDER |
| 用例名称 | 客户-商品-订单业务闭环 |
| 优先级 | P0（主流程，跨模块端到端） |
| 标记 | smoke, regression |

## 前置条件

用户已登录系统（demo 环境：登录态由 fixtures/auth.py 以 init script 注入，免登录执行）。

## 测试数据

客户与商品均由 `helpers/data_factory.py` 生成带时间戳的唯一数据。

## 步骤

1. 进入客户管理，新增客户（客户名称、手机号），保存
2. 进入商品管理，新增商品（商品名称、价格、库存），保存
3. 进入销售订单，新建订单：选择刚新增的客户和商品，数量 3，保存

## 预期结果

1. 客户新增成功
2. 商品新增成功
3. 订单保存成功，订单列表中出现该客户与商品的订单，数量为 3，状态为「待审核」

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 1 | 新增客户/客户名称/手机号/保存 | customer.add_button / customer.name_input / customer.mobile_input / customer.save_button |
| 2 | 新增商品/商品名称/价格/库存/保存 | product.add_button / product.name_input / product.price_input / product.stock_input / product.save_button |
| 3 | 新建订单/客户/商品/数量/保存 | order.add_button / order.customer_select / order.product_select / order.quantity_input / order.save_button |
