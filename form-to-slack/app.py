"""
Webhookで受け取ったフォーム回答を Slack と Notion に転送する。

エンドポイント:
  POST /webhook  → JSON {name, email, message}

通知先:
  - Slack (Incoming Webhook)
  - Notion DB (Notion API)

両方とも環境変数が未設定の場合はコンソール出力にフォールバックする（デモモード）。
"""
import os
from datetime import datetime
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

SLACK_WEBHOOK_URL = os.environ.get("SLACK_WEBHOOK_URL", "")
NOTION_TOKEN = os.environ.get("NOTION_TOKEN", "")
NOTION_DATABASE_ID = os.environ.get("NOTION_DATABASE_ID", "")
TIMEOUT_SEC = 10


def notify_slack(payload: dict) -> tuple[bool, str]:
    if not SLACK_WEBHOOK_URL:
        print(f"[DEMO] Slack通知: {payload}")
        return True, "demo"
    text = (
        ":mailbox_with_mail: 新しいフォーム回答\n"
        f"*名前:* {payload.get('name', '(未入力)')}\n"
        f"*メール:* {payload.get('email', '(未入力)')}\n"
        f"*内容:*\n{payload.get('message', '(空)')}"
    )
    res = requests.post(SLACK_WEBHOOK_URL, json={"text": text}, timeout=TIMEOUT_SEC)
    return res.ok, res.text


def register_notion(payload: dict) -> tuple[bool, str]:
    if not (NOTION_TOKEN and NOTION_DATABASE_ID):
        print(f"[DEMO] Notion登録: {payload}")
        return True, "demo"
    headers = {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json",
    }
    body = {
        "parent": {"database_id": NOTION_DATABASE_ID},
        "properties": {
            "名前": {"title": [{"text": {"content": payload.get("name", "")}}]},
            "メール": {"email": payload.get("email", "")},
            "内容": {"rich_text": [{"text": {"content": payload.get("message", "")}}]},
            "受信日時": {"date": {"start": datetime.now().isoformat()}},
        },
    }
    res = requests.post(
        "https://api.notion.com/v1/pages",
        headers=headers,
        json=body,
        timeout=TIMEOUT_SEC,
    )
    return res.ok, res.text


@app.route("/webhook", methods=["POST"])
def webhook():
    payload = request.get_json(silent=True) or {}
    slack_ok, slack_msg = notify_slack(payload)
    notion_ok, notion_msg = register_notion(payload)
    status_code = 200 if slack_ok and notion_ok else 500
    return jsonify({
        "slack": {"ok": slack_ok, "detail": slack_msg},
        "notion": {"ok": notion_ok, "detail": notion_msg},
    }), status_code


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
