# Portfolio Samples — 業務効率化ツール

クラウドソーシング案件で受注する想定の、業務効率化ツール3点のサンプル集。
いずれもPython製で、デモデータが付属しているため `pip install` 後すぐに動かせる。

| サンプル | 用途 | 想定発注額 |
|---|---|---|
| [excel-aggregator](./excel-aggregator/) | 複数Excelファイルを集計してサマリー出力 | 3〜8万円 |
| [web-scraper](./web-scraper/) | 競合サイトの商品情報を定期収集してCSV蓄積 | 3〜20万円 |
| [form-to-slack](./form-to-slack/) | Webhookでフォーム回答を Slack + Notion に転送 | 3〜20万円 |

## 共通セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate

# 各サンプル個別に
pip install -r excel-aggregator/requirements.txt
pip install -r web-scraper/requirements.txt
pip install -r form-to-slack/requirements.txt
```

各サンプルのREADMEに、課題・解決・効果・使い方・想定発注金額を記載している。

## 開発者について

- 業務改善コンサル × 開発の両輪で、要件ヒアリングから実装・運用までワンストップで対応
- 連絡先・実績の詳細はクラウドワークス／ココナラのプロフィール参照
