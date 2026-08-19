"""根 conftest：工程级公共配置。

- 将工程根目录加入 sys.path，使 helpers / fixtures 可被 tests 直接导入；
- 浏览器上下文公共参数（语言、视口）；
- 登录态：context fixture 注入 init script，页面加载前自动写入会话，
  使业务用例免登录执行（fixtures/auth.py）；
- 虚拟光标：--show-mouse 时注入鼠标位置/轨迹/点击涟漪覆盖层
  （helpers/mouse_tracer.py），供 --headed 演示观察；
- 失败证据（trace/screenshot/video/html）由 pytest.ini 的 addopts 统一输出到 reports/。
"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from fixtures.auth import LOGIN_INIT_SCRIPT  # noqa: E402
from helpers.mouse_tracer import MOUSE_TRACER_SCRIPT  # noqa: E402


def pytest_addoption(parser):
    parser.addoption(
        "--show-mouse",
        action="store_true",
        default=False,
        help="演示模式：在页面中显示鼠标位置、移动轨迹和点击涟漪",
    )


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "locale": "zh-CN",
        "viewport": {"width": 1440, "height": 900},
    }


@pytest.fixture
def context(context, request):
    """在所有页面上方注入登录态，业务用例免登录；按需注入虚拟光标。"""
    context.add_init_script(LOGIN_INIT_SCRIPT)
    if request.config.getoption("--show-mouse"):
        context.add_init_script(MOUSE_TRACER_SCRIPT)
    yield context
