# WEB-COMMON-NAV-001 全局导航与用户菜单

| 项 | 内容 |
| --- | --- |
| 用例ID | WEB-COMMON-NAV-001 |
| 模块 | COMMON |
| 用例名称 | 侧边栏导航与用户菜单 |
| 优先级 | P0（主流程，公共组件） |
| 标记 | smoke, regression |

## 前置条件

用户已登录系统（demo 环境：登录态由 fixtures/auth.py 以 init script 注入，免登录执行）。

## 步骤

1. 进入首页
2. 展开基础资料分组，点击客户管理
3. 展开销售管理分组，点击销售订单
4. 点击首页
5. 点击右上角用户菜单，点击退出登录

## 预期结果

1. 步骤2 进入客户管理页
2. 步骤3 进入销售订单页
3. 步骤4 回到首页
4. 步骤5 退出成功，回到登录页

## 元素映射

| 步骤 | 业务元素 | element_id |
| --- | --- | --- |
| 2 | 基础资料 / 客户管理 | common.nav.basic_group / common.nav.customer |
| 3 | 销售管理 / 销售订单 | common.nav.sales_group / common.nav.order |
| 4 | 首页 | common.nav.dashboard |
| 5 | 用户菜单 / 退出登录 | common.topbar.user_menu / common.nav.logout |
