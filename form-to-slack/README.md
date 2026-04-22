# フォーム → Slack + Notion 自動連携

Webhookでフォーム回答を受け取り、Slack通知とNotion DB登録を1秒で完了する。

## 課題

- 問い合わせフォームの回答を毎回Slackで共有してNotionに記録するのが面倒
- スプレッドシート確認 → Slack転記 → Notion登録、を毎回手作業
- 通知漏れ・記録漏れ・初動対応の遅れ

## 解決

フォームから直接POSTを受け取って、Slack通知 + Notion DB登録を自動実行。
- Google Forms / WordPress Contact Form 7 / Typeform など Webhook対応のフォームならどれでも接続可
- Slack / Notion が未設定でもデモモードで動作（コンソール出力）

## 効果

| 指標 | 手作業 | このツール |
|---|---|---|
| 1件あたり所要時間 | 3〜5分 | 1秒（自動） |
| 通知漏れ | 月数件 | ゼロ |
| 記録漏れ | 月数件 | ゼロ |
| 初動対応 | 数時間〜翌日 | 即時 |

## 使い方

```bash
pip install -r requirements.txt
cp .env.example .env  # SlackとNotionのキーを設定（任意。空でもデモ動作する）
python app.py
```

動作確認:
```bash
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -d '{"name":"宮下","email":"test@example.com","message":"問い合わせテスト"}'
```

> **macOSの注意**: ポート5000はmacOSのAirPlay Receiverが占有していることが多い。
> その場合は `PORT=5001 python app.py` のように別ポートで起動する（または
> システム設定 > 一般 > AirDropとHandoff から AirPlay Receiver を無効化）。

## デプロイ先

Render / Railway / Fly.io / Google Cloud Run など、Webhook URLが取れるPaaSなら可。
月額無料〜数百円の範囲で運用できる。

## 想定発注金額

- Slack通知のみ: 3〜5万円
- Slack + Notion / スプレッドシート連携: 5〜10万円
- 複数フォーム対応・条件分岐ロジック追加: 10〜20万円
