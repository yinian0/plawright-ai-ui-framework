# web-ui-testing

Web UI 自动化测试工程（Python + pytest-playwright），落地《Web UI 自动化测试人与 AI 协作实施方案》。

核心理念：**QA 维护业务意图和元素库，AI 生成、执行和维护自动化代码。**

## 资产优先级

| 级别 | 资产 | 位置 |
| --- | --- | --- |
| 一级资产 | 业务主流程测试用例 | `test-cases/` |
| 一级资产 | CSV 元素库 | `element-library/ui-elements.csv` |
| 二级资产 | Fixture / Helper / 公共能力 | `fixtures/` `helpers/` `pages/` |
| 生成资产 | Playwright 测试代码 | `tests/generated/` |
| 运行资产 | Report / Trace / Screenshot | `reports/` |

## 核心机制

- **ElementResolver**（`helpers/element_resolver.py`）：测试代码获取元素的唯一入口。
  只允许 `status=verified` 的元素，查不到即抛 `MissingElementError`（MISSING_ELEMENT 协议），
  从代码层面禁止猜 Locator。
- **MISSING_ELEMENT 流程**：缺元素 → ui-element-builder 建库 → QA 确认 → verified → 重新生成。
- **失败归因**：ui-failure-analyzer 按六类（AUTOMATION_ERROR / ELEMENT_CHANGED /
  TEST_DATA_ERROR / ENVIRONMENT_ERROR / PRODUCT_BUG / UNKNOWN）做第一轮分析，
  只有 PRODUCT_BUG 交 QA 确认。

## demo 演示站

`demo-app/` 是一个纯静态简易 ERP（参考主流 ERP 管理后台复刻：左侧分组菜单 + 顶栏搜索/通知/用户 + dashboard），
`file://` 直接加载、localStorage 存储、零依赖离线可跑。测试账号：`admin` / `123456`。

| 页面 | 内容 |
| --- | --- |
| `login.html` | 登录页（账号/密码/登录，错误提示） |
| `index.html` | 首页 dashboard（统计卡片、销售趋势折线图、业务单据统计环形图、待办事项） |
| `customer.html` | 客户管理（基础资料分组，增/改/删/查，删除走公共确认弹窗） |
| `product.html` | 商品管理（基础资料分组，增/改/删/查，名称/价格/库存） |
| `order.html` | 销售订单（销售管理分组，新建：客户+商品+数量；审核：待审核→已审核） |
| `stub.html?m=xx` | 未实现模块占位页（采购/库存/生产/财务/报表/系统管理） |

侧边栏支持分组展开/收起和整栏收起；顶栏含全局搜索框、消息铃铛、用户下拉（退出登录）。
截图走查：`python scripts/screenshot_demo.py`，输出到 `reports/demo-*.png`。

登录态机制：`conftest.py` 通过 `context.add_init_script()` 在每次页面加载前注入会话
（file:// origin 不支持 storage_state 的 localStorage 还原），业务用例免登录执行；
登录用例（WEB-AUTH-LOGIN-001）自身清除 session 后验证登录流程。
接真实系统（http/https）时改用标准 storage_state 模式，见 `fixtures/auth.py` 注释。

## 用例清单（10 条，均 smoke+regression）

| 用例 | 模块 | 内容 |
| --- | --- | --- |
| WEB-AUTH-LOGIN-001 | AUTH | 登录系统 |
| WEB-AUTH-LOGIN-002 | AUTH | 错误密码登录（负向） |
| WEB-COMMON-NAV-001 | COMMON | 侧边栏分组导航 + 用户菜单退出登录（公共组件） |
| WEB-CRM-CUSTOMER-001 | CRM | 新增客户 |
| WEB-CRM-CUSTOMER-002 | CRM | 编辑客户（修改手机号） |
| WEB-CRM-CUSTOMER-003 | CRM | 删除客户（公共确认弹窗） |
| WEB-ERP-PRODUCT-001 | PRODUCT | 新增商品 |
| WEB-ERP-ORDER-001 | ORDER | 新建订单（客户+商品→订单） |
| WEB-ERP-ORDER-002 | ORDER | 审核订单（状态流转） |
| WEB-ERP-CHAIN-001 | ORDER | 业务闭环：新增客户和商品后下单（跨模块端到端） |

## 常用命令

```bash
# 环境（venv 位于 _workspace/_env/.venv-web-ui-testing）
pip install -r requirements.txt
playwright install chromium

# 运行全部用例（自动产出 reports/report.html，失败保留 trace/screenshot/video）
# 注：pytest.ini 已配置 --slowmo=2000（每步停留 2 秒）和 --show-mouse（显示鼠标位置/轨迹/点击涟漪），
#     均为演示配置，CI 回归时移除；配 `--headed` 打开浏览器窗口观看效果最佳
pytest

# 只跑回归集 / 冒烟
pytest -m regression
pytest -m smoke

# 查看失败 trace
playwright show-trace reports/artifacts/<用例目录>/trace.zip
```

## 目录说明

| 目录 | 说明 |
| --- | --- |
| `test-cases/` | QA 编写的主流程用例，只表达业务意图，不含 locator |
| `element-library/` | CSV 元素库，单一事实源是 locator_type/value/name 三列 |
| `tests/generated/` | AI 生成的自动化代码，禁止裸 locator |
| `pages/` | Page Object 预留（重复操作沉淀时再建） |
| `fixtures/` | 登录态等 pytest fixture |
| `helpers/` | element_resolver / data_factory 等公共能力 |
| `test-data/` | 测试数据基础文件 |
| `demo-app/` | 简易 ERP 演示站（登录/工作台/客户/商品/订单，离线可跑） |
| `reports/` | 运行产物（HTML 报告、trace、截图），不入库 |
| `skills/` | 三个 AI Skill 规范文档（建库 / 生成 / 失败分析） |
