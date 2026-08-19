"""测试数据生成能力。

原则：重复执行稳定率是第一阶段验收指标之一，
业务数据（如客户名称）必须带唯一后缀，避免脏数据导致重复执行失败。
"""

import json
import time
from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parents[1] / "test-data"


def load_test_data(name: str) -> dict:
    """加载 test-data/<name>.json。"""
    with open(TEST_DATA_DIR / f"{name}.json", encoding="utf-8") as f:
        return json.load(f)


def unique_customer() -> dict:
    """生成带时间戳的唯一客户数据，保证用例可重复执行。"""
    base = load_test_data("crm_customer")
    suffix = time.strftime("%H%M%S")
    return {
        "name": f"{base['customer_name_prefix']}{suffix}",
        "mobile": f"{base['mobile_prefix']}{int(time.time()) % 10**8:08d}",
    }


def unique_product() -> dict:
    """生成带时间戳的唯一商品数据，保证用例可重复执行。"""
    base = load_test_data("erp_product")
    suffix = time.strftime("%H%M%S")
    return {
        "name": f"{base['product_name_prefix']}{suffix}",
        "price": base["price"],
        "stock": base["stock"],
    }
