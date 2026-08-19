"""登录态注入。

原则（实施方案：优先复用登录状态，禁止每条用例重复登录）：
所有业务用例免登录执行，登录流程本身只由 WEB-AUTH-LOGIN-001 验证。

demo 环境（file://）说明：
storage_state 的 localStorage 还原需要 Playwright 导航到对应 origin 写入，
而 file:// origin 不支持该操作，因此 demo 环境改用
`context.add_init_script()` —— 每次页面加载前自动写入会话。

接真实系统（http/https）时改用标准 storage_state 模式：
1. 执行一次真实登录流程（UI 或登录接口）；
2. `context.storage_state(path=".auth/state.json")` 导出登录态；
3. 在 browser_context_args 中注入 `"storage_state": ...`。
"""

# 每个页面加载前执行的脚本：写入 demo 会话
LOGIN_INIT_SCRIPT = "localStorage.setItem('erp_session', JSON.stringify({username: 'admin'}));"
