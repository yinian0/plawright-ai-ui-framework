# WEB-ERP-PRODUCT-001 新增商品

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-ERP-PRODUCT-001 |
| 模块 | PRODUCT |
| 用例名称 | 新增商品 |
| 优先级 | P0（主流程） |
| 标记 | smoke, regression |

## 前置条件

用户已登录系统（demo 环境：登录态由 fixtures/auth.py 以 init script 注入，免登录执行）。

## 测试数据

由 `helpers/data_factory.unique_product()` 生成带时间戳的唯一商品名称，
基础数据见 `test-data/erp_product.json`。

## 步骤

1. 进入商品管理
2. 点击新增商品
3. 输入商品名称
4. 输入价格
5. 输入库存
6. 点击保存

## 预期结果

1. 保存成功（页面出现「保存成功」提示）
2. 商品列表中可以查询到刚刚新增的商品

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 新增商品 | product.add_button |
| 3 | 商品名称 | product.name_input |
| 4 | 价格 | product.price_input |
| 5 | 库存 | product.stock_input |
| 6 | 保存 | product.save_button |
| 预期2 | 商品查询 | product.search_input |
