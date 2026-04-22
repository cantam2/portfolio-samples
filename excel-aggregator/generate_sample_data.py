"""デモ用のサンプルExcelを input/ に生成する。"""
from pathlib import Path
import random
import pandas as pd

INPUT_DIR = Path(__file__).parent / "input"
SHOPS = ["東京支店", "大阪支店", "福岡支店"]
CATEGORIES = ["飲料", "食品", "雑貨", "衣料"]
DAYS_IN_MONTH = 30


def main() -> None:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    random.seed(42)
    for shop in SHOPS:
        rows = [
            {
                "日付": f"2026-04-{day:02d}",
                "カテゴリ": random.choice(CATEGORIES),
                "売上": random.randint(10000, 100000),
            }
            for day in range(1, DAYS_IN_MONTH + 1)
        ]
        df = pd.DataFrame(rows)
        df.to_excel(INPUT_DIR / f"{shop}.xlsx", index=False)
        print(f"生成: {shop}.xlsx ({len(rows)}件)")


if __name__ == "__main__":
    main()
