"""元素解析器：CSV 元素库 -> Playwright Locator 的唯一入口。

强约束（对应实施方案第九章「禁止 AI 猜 Locator」）：
1. 测试代码中的所有页面交互元素必须通过本解析器获取；
2. 只允许使用 status=verified 的元素；
3. 元素不存在或状态不可用时抛出 MissingElementError，
   消息按方案定义的 MISSING_ELEMENT 格式输出，进入补元素流程。

Locator 单一事实源：locator_type / locator_value / locator_name 三个字段，
playwright_locator 列仅作可读展示，不参与运行。
"""

import csv
from pathlib import Path

from playwright.sync_api import Locator, Page

CSV_PATH = Path(__file__).resolve().parents[1] / "element-library" / "ui-elements.csv"

# locator_type -> 解析方式。优先级规范（实施方案第五章）：
# 推荐 role / label / testid / placeholder / text，必要时 css，xpath 仅作兜底。
_LOCATOR_BUILDERS = {
    "role": lambda page, row: page.get_by_role(row["locator_value"], name=row["locator_name"] or None),
    "label": lambda page, row: page.get_by_label(row["locator_name"] or row["locator_value"]),
    "testid": lambda page, row: page.get_by_test_id(row["locator_value"]),
    "placeholder": lambda page, row: page.get_by_placeholder(row["locator_name"] or row["locator_value"]),
    "text": lambda page, row: page.get_by_text(row["locator_value"]),
    "css": lambda page, row: page.locator(row["locator_value"]),
    "xpath": lambda page, row: page.locator(f"xpath={row['locator_value']}"),
}


class MissingElementError(Exception):
    """元素库中缺少可用元素，输出 MISSING_ELEMENT 结构化信息。"""

    def __init__(self, element_id: str, case_id: str = "", step: str = "", reason: str = "NOT_FOUND"):
        self.element_id = element_id
        self.case_id = case_id
        self.step = step
        self.reason = reason  # NOT_FOUND / NOT_VERIFIED
        super().__init__(self._format())

    def _format(self) -> str:
        return (
            "MISSING_ELEMENT\n"
            f"原因: {self.reason}\n"
            f"元素: {self.element_id}\n"
            f"用例: {self.case_id or '-'}\n"
            f"步骤: {self.step or '-'}"
        )


class ElementResolver:
    """加载 ui-elements.csv，按 element_id 解析为 Playwright Locator。"""

    def __init__(self, csv_path: Path | str = CSV_PATH):
        self._rows: dict[str, dict] = {}
        with open(csv_path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                self._rows[row["element_id"]] = row

    def get(self, element_id: str) -> dict:
        """返回元素记录；不存在时抛 MissingElementError。"""
        row = self._rows.get(element_id)
        if row is None:
            raise MissingElementError(element_id, reason="NOT_FOUND")
        return row

    def locator(self, page: Page, element_id: str, case_id: str = "", step: str = "") -> Locator:
        """解析 element_id 为 Locator，仅允许 status=verified 的元素。"""
        row = self._rows.get(element_id)
        if row is None:
            raise MissingElementError(element_id, case_id, step, reason="NOT_FOUND")
        if row["status"] != "verified":
            raise MissingElementError(element_id, case_id, step, reason=f"NOT_VERIFIED(status={row['status']})")
        builder = _LOCATOR_BUILDERS.get(row["locator_type"])
        if builder is None:
            raise MissingElementError(element_id, case_id, step, reason=f"UNKNOWN_LOCATOR_TYPE({row['locator_type']})")
        return builder(page, row)
