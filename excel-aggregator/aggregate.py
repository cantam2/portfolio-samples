"""
複数のExcelファイルを集計してサマリーExcelを出力する。

ユースケース:
  各支店・各部署から送られてくる月次売上Excelを統合し、
  カテゴリ別・支店別の集計を自動算出する。
"""
from pathlib import Path
import pandas as pd

INPUT_DIR = Path(__file__).parent / "input"
OUTPUT_FILE = Path(__file__).parent / "output" / "summary.xlsx"


def load_all_excels(input_dir: Path) -> pd.DataFrame:
    files = sorted(input_dir.glob("*.xlsx"))
    if not files:
        raise FileNotFoundError(f"{input_dir} に .xlsx ファイルがありません")

    dfs = []
    for f in files:
        df = pd.read_excel(f)
        df["支店"] = f.stem
        dfs.append(df)
    return pd.concat(dfs, ignore_index=True)


def build_summary(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "カテゴリ別": df.groupby("カテゴリ")["売上"].sum().reset_index(),
        "支店別": df.groupby("支店")["売上"].sum().reset_index(),
        "明細": df,
    }


def write_excel(summary: dict[str, pd.DataFrame], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet, df in summary.items():
            df.to_excel(writer, sheet_name=sheet, index=False)


def main() -> None:
    df = load_all_excels(INPUT_DIR)
    summary = build_summary(df)
    write_excel(summary, OUTPUT_FILE)
    print(f"集計完了: {OUTPUT_FILE}")
    print(f"  取込ファイル数: {len(list(INPUT_DIR.glob('*.xlsx')))}")
    print(f"  総売上: {df['売上'].sum():,} 円")


if __name__ == "__main__":
    main()
