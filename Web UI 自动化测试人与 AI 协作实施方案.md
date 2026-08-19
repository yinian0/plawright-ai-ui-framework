# Web UI 自动化测试人与 AI 协作实施方案

## 一、目标

针对 Web 系统的**核心业务主流程**建设稳定、可长期回归的 UI 自动化测试能力。

整体思路不是让 AI 每次执行测试时重新理解页面，而是把页面元素提前沉淀为**CSV 元素库**。QA 维护业务测试意图，AI 基于测试用例和已经确认的元素库生成 Playwright 自动化代码；执行失败后由 AI 先做失败归因，只有疑似产品 Bug 才交由 QA 确认并提交。

最终形成：

```text
QA 主流程用例
      +
CSV 元素库
      ↓
AI 生成 Playwright 自动化代码
      ↓
自动执行
      ↓
AI 分析失败原因
      ↓
QA 只处理需要人工判断的问题
```

核心原则：

> **主流程测试用例 + 元素库是需要长期维护的核心测试资产；自动化代码可以由 AI 持续生成和维护。**

Playwright 的 ARIA Snapshot 可以将页面 Accessibility Tree 表达为 YAML，非常适合 Agent 理解当前页面结构；Playwright CLI 面向 Coding Agent 的交互同样基于 accessibility snapshot 和 element refs。因此这里将它定位为**元素库建设和维护工具**，而不是每条测试用例运行前都必须执行的步骤。

---

# 二、整体流程

整个 Web 自动化分为三个阶段：

```text
                 Web UI 自动化测试
                         │
        ┌────────────────┼────────────────┐
        │                │                │
    资产建设          用例生成          回归执行
        │                │                │
        ▼                ▼                ▼
    主流程用例        测试用例          Playwright
    CSV元素库      + CSV元素库            执行
                         │                │
                         ▼                ▼
                    AI生成代码         AI分析结果
                                           │
                                    QA确认疑似Bug
                                           │
                                       Bug Skill
```

---

# 三、阶段一：QA 编写主流程测试用例

Web UI 自动化主要用于覆盖稳定、重要、重复执行价值高的业务主流程。

这部分仍然建议由 QA 编写。

原因不是 AI 不会生成测试用例，而是 QA 对以下内容承担最终责任：

* 哪些业务必须覆盖；
* 主流程应该怎么走；
* 什么结果才代表业务正确；
* 哪些业务风险必须验证。

例如：

```text
用例ID：WEB-CRM-CUSTOMER-001
模块：CRM
用例名称：新增客户

前置条件：
销售人员已经登录系统，并拥有客户管理权限。

步骤：
1. 进入客户管理
2. 点击新增客户
3. 输入客户名称
4. 输入手机号
5. 点击保存

预期结果：
1. 保存成功
2. 客户列表中可以查询到刚刚新增的客户
```

测试用例只表达：

```text
做什么
+
输入什么
+
什么算正确
```

不包含：

```text
CSS
XPath
DOM
Playwright Locator
Playwright API
```

业务测试用例和技术实现保持解耦。

---

# 四、阶段二：建立 CSV 元素库

这是整个 Web 自动化方案最重要的基础资产之一。

## 4.1 元素库解决什么问题

如果没有元素库：

```text
测试步骤
   ↓
AI打开浏览器
   ↓
重新理解页面
   ↓
寻找元素
   ↓
判断应该操作哪个元素
   ↓
生成Locator
   ↓
生成代码
```

那么每生成一条用例都需要重新探索页面：

* 速度慢；
* Token 和浏览器操作成本高；
* 相同页面重复识别；
* AI 每次存在识别错误的可能；
* 测试结果不够确定。

引入元素库以后：

```text
测试步骤
   ↓
查询元素库
   ↓
找到已经验证的业务元素
   ↓
直接获取Locator
   ↓
生成Playwright代码
```

因此：

> **页面识别只发生在元素库建设和页面发生变化的时候，而不是每条自动化用例生成的时候。**

---

# 五、元素库建设流程

第一次建设某个页面时：

```text
QA确定需要覆盖的页面
        ↓
Agent使用Playwright打开页面
        ↓
获取ARIA Snapshot
        ↓
AI分析页面可操作元素
        ↓
生成候选元素和Locator
        ↓
Playwright实际验证Locator
        ↓
QA首次审核
        ↓
写入CSV元素库
        ↓
status = verified
```

Playwright 官方建议优先采用面向用户的属性和显式契约来构建稳定 locator，例如 `getByRole()`；其内置 locator 同时支持 label、text、test id 等定位方式。

因此我们内部可以制定 Locator 使用规范：

```text
推荐：
getByRole
getByLabel
getByTestId
getByPlaceholder
getByText

必要时：
CSS

最后兜底：
XPath
```

这里不是要求 Agent 永远只用某一种定位方式，而是要求：

> **最终写入元素库的 Locator 必须经过实际页面验证。**

---

# 六、CSV 元素库结构

第一阶段只维护一份：

```text
ui-elements.csv
```

不建设数据库，也不建设额外元素管理平台。

建议字段：

| 字段                 | 说明                        | 示例                    |
| ------------------ | ------------------------- | --------------------- |
| module             | 业务模块                      | CRM                   |
| page_id            | 页面唯一 ID                   | crm.customer.list     |
| page_name          | 页面名称                      | 客户管理                  |
| route              | 页面路由                      | /crm/customer         |
| element_id         | 元素唯一 ID                   | customer.add_button   |
| element_name       | QA理解的业务名称                 | 新增客户                  |
| element_type       | 元素类型                      | button                |
| locator_type       | 定位方式                      | role                  |
| locator_value      | 核心定位值                     | button                |
| locator_name       | accessible name / label 等 | 新增客户                  |
| playwright_locator | 最终 Playwright Locator     | `page.getByRole(...)` |
| status             | 当前状态                      | verified              |
| source             | 元素来源                      | aria_snapshot         |
| last_verified_at   | 最后验证时间                    | 2026-08-18            |
| remark             | 备注                        | 客户列表新增按钮              |

实际 CSV：

```csv
module,page_id,page_name,route,element_id,element_name,element_type,locator_type,locator_value,locator_name,playwright_locator,status,source,last_verified_at,remark
CRM,crm.customer.list,客户管理,/crm/customer,customer.add_button,新增客户,button,role,button,新增客户,"page.getByRole('button', { name: '新增客户' })",verified,aria_snapshot,2026-08-18,客户列表新增按钮
CRM,crm.customer.edit,客户编辑,/crm/customer/edit,customer.name_input,客户名称,textbox,label,客户名称,客户名称,"page.getByLabel('客户名称')",verified,aria_snapshot,2026-08-18,
CRM,crm.customer.edit,客户编辑,/crm/customer/edit,customer.mobile_input,手机号,textbox,label,手机号,手机号,"page.getByLabel('手机号')",verified,aria_snapshot,2026-08-18,
CRM,crm.customer.edit,客户编辑,/crm/customer/edit,customer.save_button,保存,button,role,button,保存,"page.getByRole('button', { name: '保存' })",verified,aria_snapshot,2026-08-18,
```

元素状态建议固定为：

```text
candidate     AI已发现，尚未人工确认
verified      已验证，可用于生成自动化代码
invalid       当前无法使用
deprecated    页面已经删除或元素已经废弃
```

正常生成自动化测试：

> **只允许使用 `status=verified` 的元素。**

---

# 七、公共组件也进入元素体系

除了页面自身元素，还会存在大量跨页面公共组件，例如：

```text
导航菜单
表格
分页
弹窗
日期选择器
下拉框
树形选择器
组织选择
人员选择
上传组件
确认弹窗
```

第一阶段 CSV 中可以通过：

```text
module = COMMON
```

进行区分。

例如：

```csv
COMMON,common.dialog,公共弹窗,,common.dialog.confirm,确认,button,role,button,确认,"page.getByRole('button', { name: '确认' })",verified,aria_snapshot,2026-08-18,公共确认按钮
```

这样每个业务页面不用重复维护同一个组件。

后续元素规模足够大以后，再考虑拆成：

```text
pages.csv
elements.csv
components.csv
```

第一阶段没有必要提前复杂化。

---

# 八、阶段三：AI 根据测试用例 + 元素库生成自动化代码

核心输入只有：

```text
主流程测试用例
        +
ui-elements.csv
        +
现有Playwright项目
        ↓
       AI
        ↓
Playwright自动化代码
```

例如 QA 用例：

```text
1. 进入客户管理
2. 点击新增客户
3. 输入客户名称
4. 输入手机号
5. 点击保存
```

AI首先进行元素映射：

```text
新增客户
↓
customer.add_button

客户名称
↓
customer.name_input

手机号
↓
customer.mobile_input

保存
↓
customer.save_button
```

然后直接读取：

```text
playwright_locator
```

生成：

```ts
await page.getByRole('button', { name: '新增客户' }).click();

await page.getByLabel('客户名称').fill(customerName);

await page.getByLabel('手机号').fill(mobile);

await page.getByRole('button', { name: '保存' }).click();
```

AI在这个阶段**不需要再打开浏览器识别这些元素**。

---

# 九、必须设置一个强约束：禁止 AI 猜 Locator

这是整个方案能否稳定的关键。

正常生成代码时：

```text
测试步骤
   ↓
查询CSV元素库
   ↓
找到verified元素
   ↓
生成代码
```

如果出现：

```text
步骤：

点击「生成报表」
```

但是 CSV 中不存在：

```text
生成报表
```

AI不允许：

```ts
page.locator('.report-btn')
```

不允许临时猜一个 Locator。

必须返回：

```text
MISSING_ELEMENT

模块：财务报表
页面：报表列表
元素：生成报表
用例：WEB-REPORT-001
步骤：Step 4
```

然后进入：

```text
补元素流程
```

---

# 十、缺少元素时的处理流程

```text
MISSING_ELEMENT
        ↓
Agent打开对应页面
        ↓
获取ARIA Snapshot
        ↓
AI寻找目标业务元素
        ↓
生成候选Locator
        ↓
Playwright验证元素唯一性
        ↓
实际执行一次操作
        ↓
人工确认
        ↓
写入ui-elements.csv
        ↓
status = verified
        ↓
重新执行代码生成
```

ARIA Snapshot 因此只承担：

> **元素发现和元素维护。**

而不是：

> 每条测试脚本生成前重新扫描整个页面。

---

# 十一、自动化代码生成 Agent / Skill

建议第一阶段封装：

```text
ui-test-generator
```

核心规则：

```text
角色：
你是Web UI自动化测试代码生成Agent。

输入：
1. QA主流程测试用例
2. ui-elements.csv
3. 当前Playwright项目
4. 项目已有Fixture、Helper和公共方法

任务：
将业务测试用例转换成Playwright自动化测试。

元素规则：

1. 所有页面操作只能使用ui-elements.csv中status=verified的元素。

2. 禁止自行创建新的Locator。

3. 如果元素不存在，返回MISSING_ELEMENT。

4. 禁止为了完成代码生成而自行猜测元素。

测试规则：

1. 不得删除业务步骤。
2. 测试用例中的预期结果必须转换成Assertion。
3. 不得为了让测试通过删除或修改Assertion。
4. 不得擅自修改测试数据和业务预期。

工程规则：

优先复用项目已有：
Fixture
Page Object
Helper
公共方法
登录状态
测试数据生成能力

禁止重复实现已有能力。

输出：
1. Playwright自动化代码
2. 使用的element_id
3. Assertion列表
4. Missing Element
5. 测试用例中存在的歧义
```

这样 AI 就不是一个自由发挥的“代码生成器”，而是一个**受业务用例和元素库约束的代码生成器**。

---

# 十二、人工代码审核怎么处理

第一阶段保留：

```text
AI生成自动化代码
        ↓
人工审核
        ↓
执行
```

但审核重点不是逐行检查 Playwright API，而是检查：

```text
业务步骤有没有遗漏

元素映射有没有错误

Assertion是否正确

测试数据有没有问题

有没有修改业务预期
```

随着运行数据积累，可以逐渐演变成：

```text
新增测试
↓
人工审核一次
↓
进入自动化回归集
↓
以后正常回归不再审核代码
```

只有以下情况重新进入审核：

```text
测试用例发生变化

元素发生重大变化

AI修改测试逻辑

新增Assertion

失败无法自动判断
```

---

# 十三、回归执行流程

审核通过以后进入稳定回归集。

每次发版或者需要回归：

```text
自动触发 / 人工触发
        ↓
Playwright Test
        ↓
执行主流程自动化
        ↓
生成执行结果
```

Playwright 可以直接运行在 CI 环境中，其测试运行和报告能力适合进入持续回归流水线。

建议失败时保留：

```text
Error Stack

Trace

Screenshot

Console

Network

HTML Report
```

Playwright Trace Viewer 能够查看测试执行时间线、每一步操作、DOM snapshot 和网络请求等信息，非常适合作为 AI 判断失败原因的主要证据。

---

# 十四、执行失败不能直接认为是 Bug

正确流程是：

```text
Playwright FAIL
        ↓
AI失败分析
        ↓
失败分类
```

统一定义六类：

```text
AUTOMATION_ERROR
自动化代码自身问题

ELEMENT_CHANGED
页面元素发生变化

TEST_DATA_ERROR
测试数据问题

ENVIRONMENT_ERROR
测试环境问题

PRODUCT_BUG
疑似产品Bug

UNKNOWN
AI暂时无法准确判断
```

---

# 十五、AI 失败分析

建议封装第二个 Skill：

```text
ui-failure-analyzer
```

输入：

```text
测试用例

测试代码

ui-elements.csv

Error Stack

Trace

Screenshot

Console

Network

执行报告
```

AI首先回答：

```text
为什么失败？
```

而不是直接回答：

```text
是不是Bug？
```

例如：

```text
测试步骤：
点击「保存」

执行结果：
等待30秒没有找到按钮

元素库：
customer.save_button

历史Locator：
getByRole('button', { name: '保存' })

当前页面Snapshot：
button "提交"

判断：

ELEMENT_CHANGED
```

这种问题不需要 QA 去看。

---

# 十六、元素变化后的自动维护

出现：

```text
ELEMENT_CHANGED
```

以后：

```text
旧Locator失效
        ↓
Agent打开对应页面
        ↓
重新获取ARIA Snapshot
        ↓
结合：
旧元素
元素业务名称
测试步骤
当前页面上下文
        ↓
寻找候选新元素
        ↓
实际验证
        ↓
生成元素变更建议
```

例如：

```text
element_id:
customer.save_button

旧：
button "保存"

新：
button "提交"

判断：
可能是UI文案变更

confidence:
high
```

如果只是技术定位变化：

```text
AI更新CSV
↓
重新执行
```

如果：

```text
保存 → 提交
```

可能已经涉及业务语义变化：

```text
交给QA确认
```

因此元素库维护策略是：

> **首次集中建库，后续按失败结果增量维护。**

---

# 十七、哪些东西 AI 可以自动修

可以自动修：

```text
Playwright语法错误

公共方法调用错误

等待方式问题

Fixture使用问题

已经确认过的Locator变更

测试框架自身问题
```

修复以后：

```text
AI修复
↓
自动重跑
```

Playwright 当前官方 Test Agents 本身已经提供 planner、generator、healer 三种角色，说明“生成测试—执行—修复”的 Agent 工作模式已经成为 Playwright 官方支持方向。

但在实际业务测试中需要比通用 healer 更严格地限制修改范围。

---

# 十八、AI 绝对不能自动修改什么

以下内容必须禁止 AI 为了让测试通过而修改：

```text
业务测试步骤

预期结果

Assertion

业务规则

权限结果

状态结果

金额结果

财税业务计算结果
```

例如原测试：

```ts
await expect(status).toHaveText('审核成功');
```

实际系统显示：

```text
审核失败
```

AI不能修改成：

```ts
await expect(status).toHaveText('审核失败');
```

然后宣布测试通过。

原则：

> **AI 可以修自动化实现，不能修改 QA 定义的业务正确性。**

---

# 十九、疑似产品 Bug 流程

AI判断：

```text
PRODUCT_BUG
```

以后先生成：

```text
疑似Bug
```

内容包括：

```text
用例ID

用例名称

模块

失败步骤

前置条件

操作步骤

预期结果

实际结果

Screenshot

Trace

Console异常

Network异常

失败时间

AI判断依据
```

然后：

```text
疑似产品Bug
        ↓
QA人工确认
        ↓
        ├── 不是Bug
        │      ↓
        │  修正用例 / 数据 / 自动化
        │
        └── 确认Bug
               ↓
           调用Bug Skill
               ↓
           测试管理平台
               ↓
           通知对应开发
```

这里保留人工确认是必要的。

AI负责减少 QA 需要检查的失败数量，而不是代替 QA 最终定义 Bug。

---

# 二十、最终完整人机协作流程

最终流程可以收敛成：

```text
┌──────────────────────────────────────────────┐
│               ① QA定义测试                  │
│                                              │
│            编写业务主流程用例                │
└──────────────────────┬───────────────────────┘
                       ↓
┌──────────────────────────────────────────────┐
│               ② 元素资产建设                │
│                                              │
│ Playwright + ariaSnapshot                    │
│              ↓                               │
│ AI提取页面元素                               │
│              ↓                               │
│ AI验证Locator                                │
│              ↓                               │
│ QA首次确认                                   │
│              ↓                               │
│ ui-elements.csv                              │
└──────────────────────┬───────────────────────┘
                       ↓
┌──────────────────────────────────────────────┐
│               ③ AI生成自动化                │
│                                              │
│      主流程用例 + CSV元素库                  │
│                 ↓                            │
│        ui-test-generator                     │
│                 ↓                            │
│       Playwright自动化代码                   │
│                 ↓                            │
│          初期人工审核                        │
└──────────────────────┬───────────────────────┘
                       ↓
┌──────────────────────────────────────────────┐
│                 ④ 自动执行                  │
│                                              │
│             Playwright Test                  │
│                    ↓                         │
│            ┌───────┴────────┐                │
│           PASS             FAIL              │
└──────────────────────────────┬───────────────┘
                               ↓
┌──────────────────────────────────────────────┐
│                 ⑤ AI失败分析                │
│                                              │
│          ui-failure-analyzer                 │
│                     ↓                        │
│ AUTOMATION / ELEMENT / DATA / ENV / BUG      │
└───────────┬──────────┬───────────────┬───────┘
            ↓          ↓               ↓
         AI修复     更新元素库      疑似产品Bug
            │          │               │
            └──────┬───┘               ↓
                   ↓                  QA确认
                 重跑                   ↓
                                    Bug Skill
                                       ↓
                                  测试管理平台
                                       ↓
                                    通知开发
```

---

# 二十一、建议建设三个 Skill

## Skill 1：`ui-element-builder`

负责元素库建设。

```text
输入：
页面
登录信息 / 现有登录状态

执行：
打开页面
↓
获取ARIA Snapshot
↓
识别可操作元素
↓
生成Locator
↓
验证Locator

输出：
CSV候选元素
```

QA确认后进入：

```text
ui-elements.csv
```

---

## Skill 2：`ui-test-generator`

负责：

```text
测试用例
+
CSV元素库
+
Playwright工程
        ↓
生成自动化测试代码
```

核心约束：

> 禁止生成元素库中不存在的 Locator。

---

## Skill 3：`ui-failure-analyzer`

负责：

```text
执行失败
↓
读取完整执行证据
↓
失败归因
↓
给出下一步操作
```

例如：

```text
ELEMENT_CHANGED
→ 调用 ui-element-builder

AUTOMATION_ERROR
→ 修改测试代码并重跑

PRODUCT_BUG
→ 生成疑似Bug交给QA

TEST_DATA_ERROR
→ 提示修复测试数据
```

三个 Skill 稳定之后，再通过一个上层 Agent 串联起来。

---

# 二十二、代码仓库建议结构

```text
web-ui-testing/

├── test-cases/
│   ├── crm/
│   ├── tax/
│   └── accounting/
│
├── element-library/
│   └── ui-elements.csv
│
├── tests/
│   └── generated/
│
├── pages/
│
├── fixtures/
│
├── helpers/
│
├── test-data/
│
├── reports/
│
├── skills/
│   ├── ui-element-builder/
│   ├── ui-test-generator/
│   └── ui-failure-analyzer/
│
└── playwright.config.ts
```

其中真正重要的资产优先级：

```text
一级资产
业务主流程测试用例

一级资产
ui-elements.csv

二级资产
Fixture / Helper / 公共测试能力

生成资产
Playwright测试代码

运行资产
Report / Trace / Screenshot
```

---

# 二十三、实施阶段

不建议第一步就把整个系统全部页面扫一遍。

应该采取：

> **用例驱动建库。**

例如先选择一个业务模块的 10～20 条核心主流程：

```text
主流程用例
     ↓
统计涉及页面
     ↓
只扫描这些页面
     ↓
建立CSV元素库
     ↓
生成自动化代码
     ↓
执行
     ↓
跑通失败分析
```

这样每建一个元素，都有真实测试用例使用。

避免建立大量：

```text
没人使用
+
未来可能失效
```

的元素。

---

# 二十四、第一阶段验收指标

第一阶段不要只看“生成了多少自动化代码”，重点看以下指标：

| 指标        | 衡量内容                           |
| --------- | ------------------------------ |
| 元素首次识别准确率 | AI 建库准确程度                      |
| 元素匹配成功率   | 测试步骤能否正确映射 CSV 元素              |
| 首次代码可执行率  | AI 生成代码无需修改即可运行比例              |
| 人工代码修改率   | AI 生成代码需要人工修改的比例               |
| 重复执行稳定率   | 同一批用例多次执行稳定程度                  |
| 失败归因准确率   | AI 对失败类型判断是否准确                 |
| Bug 筛选准确率 | PRODUCT_BUG 中最终 QA 确认为 Bug 的比例 |
| QA 人工介入次数 | 一次完整回归需要多少次人工参与                |

其中最关键的指标不是：

```text
生成速度
```

而是：

> **一轮完整回归到底还需要 QA 人工介入多少次。**

---

# 二十五、最终的人机职责边界

| 工作               | QA     | AI       |
| ---------------- | ------ | -------- |
| 确定自动化范围          | 负责     | 辅助       |
| 编写主流程测试用例        | 负责     | 辅助       |
| 页面元素扫描           | 不负责    | 负责       |
| 生成 Locator       | 审核     | 负责       |
| 维护 CSV 元素库       | 确认重要变化 | 主要负责     |
| 生成 Playwright 代码 | 初期审核   | 负责       |
| 自动执行             | 不参与    | 负责       |
| 失败分析             | 最终判断   | 第一轮分析    |
| 自动化代码修复          | 必要时审核  | 负责       |
| 元素变化修复           | 重要变化确认 | 负责       |
| 产品 Bug 确认        | 负责     | 提供判断     |
| Bug 信息整理         | 不重复整理  | 负责       |
| Bug 提交           | 确认后触发  | 调用 Skill |
| 通知开发             | 不手工整理  | 自动完成     |

最终可以概括为：

> **QA 负责定义“测什么”和“什么才算正确”；CSV 元素库负责定义“页面上的业务对象在哪里”；AI 负责把两者转换成 Playwright 自动化代码，并完成执行、诊断和技术层面的修复。**

这样 Web UI 自动化就不再是一套需要 QA 持续维护大量脚本的体系，而逐渐变成：

```text
QA维护业务意图
        +
维护少量关键测试资产
        ↓
AI持续生成、执行和维护自动化
```

这才是这套人与 AI 协作 Web 自动化方案最终要达到的状态。
