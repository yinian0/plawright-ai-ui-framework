"""生成 demo 站截图，用于视觉走查与文档。

用法：
    python scripts/screenshot_demo.py
输出：
    reports/demo-login.png / demo-index.png / demo-customer.png / demo-mouse.png
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from helpers.mouse_tracer import MOUSE_TRACER_SCRIPT  # noqa: E402

DEMO = ROOT / "demo-app"
OUT = ROOT / "reports"
OUT.mkdir(exist_ok=True)

LOGIN_INIT_SCRIPT = "localStorage.setItem('erp_session', JSON.stringify({username: 'admin'}));"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1600, "height": 1000}, locale="zh-CN")
        context.add_init_script(LOGIN_INIT_SCRIPT)
        page = context.new_page()

        page.goto((DEMO / "login.html").as_uri())
        page.evaluate("localStorage.removeItem('erp_session')")
        page.reload()
        page.screenshot(path=str(OUT / "demo-login.png"))

        page.goto((DEMO / "index.html").as_uri())
        page.screenshot(path=str(OUT / "demo-index.png"))

        page.goto((DEMO / "customer.html").as_uri())
        page.screenshot(path=str(OUT / "demo-customer.png"))

        # 虚拟光标效果验证：跳变滑行动画（中途截图）+ 点击涟漪
        context.add_init_script(MOUSE_TRACER_SCRIPT)
        page.reload()
        page.mouse.move(300, 300)
        page.mouse.move(287, 96)          # 单步跳变，触发插值滑动
        page.wait_for_timeout(250)        # 滑动中途截图：光标在路径上、轨迹渐进出现
        page.mouse.down()
        page.screenshot(path=str(OUT / "demo-mouse.png"))
        page.mouse.up()

        browser.close()
    print("screenshots saved to", OUT)


if __name__ == "__main__":
    main()
