#!/usr/bin/env python3
"""
スプレッドシートに機能要件を書き込むスキル
"""
import os
import json
import gspread
from google.oauth2.service_account import Credentials

def write_requirement_to_spreadsheet(requirement_data):
    """
    機能要件をスプレッドシートに書き込む
    """
    # サービスアカウントキーのパス
    key_path = "/Users/kosei/Desktop/キャリア系/Dive/FESシステム開発/stivot/stivot2.5-projects/yoken_ai_spreadsheed_key_json/requirementswriter_spreadsheet_key.json"

    # 認証設定
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    # サービスアカウント認証
    credentials = Credentials.from_service_account_file(key_path, scopes=scope)
    client = gspread.authorize(credentials)

    # スプレッドシートを開く
    spreadsheet_id = "1obHa43wSXOkUE7mON40ZCgiCQjVmjzyLPREiDOS_IWE"
    spreadsheet = client.open_by_key(spreadsheet_id)
    worksheet = spreadsheet.worksheet("機能要件一覧")

    # データを準備
    row_data = [
        requirement_data.get("大分類", ""),
        requirement_data.get("機能名", ""),
        requirement_data.get("概要", ""),
        requirement_data.get("ロール", ""),
        requirement_data.get("ユーザーストーリー", ""),
        requirement_data.get("対象画面/機能", ""),
        requirement_data.get("画面構成と操作プロセスイメージ", ""),
        requirement_data.get("詳細種別", ""),
        requirement_data.get("入力", ""),
        requirement_data.get("出力", ""),
        requirement_data.get("処理フロー", ""),
        requirement_data.get("ビジネスルール", ""),
        requirement_data.get("例外/エラー", ""),
        requirement_data.get("技術的制約", ""),
        requirement_data.get("非機能", ""),
        requirement_data.get("外部IF/連携先", ""),
        requirement_data.get("依存関係", ""),
        requirement_data.get("優先度", ""),
        requirement_data.get("MVP判定", ""),
        requirement_data.get("影響範囲", ""),
        requirement_data.get("難易度", ""),
        requirement_data.get("リスク", ""),
        requirement_data.get("ステータス", ""),
        requirement_data.get("テスト観点", ""),
        requirement_data.get("Content", "")
    ]

    # 新しい行を追加
    worksheet.append_row(row_data)

    return "機能要件をスプレッドシートに書き込みました"

if __name__ == "__main__":
    # メール仕様とシステム内通知仕様を含むContent
    content = """## メール仕様詳細
- Subject: [New Booking Request] Received via Website (Reservation ID: {{reservation_id}})
- Reservation IDテキスト自体をCustomer Invoice Pageへのハイパーリンクにする
- カレンダーリンク: Week表示、lesson_dateが週の最左列に来るよう表示
- 添付: インボイスPDF

## システム内通知仕様
- 種別: 通知
- 通知名: New Booking Request via Website
- Category: General
- 受信者: 全管理者
- トリガー: Webサイト経由でReservationが作成されたとき
- Informationセクション: From=Stivot website → to all admins, Category=General, Subject=[New Booking Request] Received via Website (Reservation ID: {{reservation_id}}), Link=Customer Invoice Page, Received=通知受信日時
- Contentセクション: メール本文と同内容を表示"""

    # 機能要件データ
    requirement = {
        "大分類": "通知",
        "機能名": "Webサイト予約通知機能",
        "概要": "Webサイト経由の予約作成時に管理者へメール・システム内通知を送信",
        "ロール": "管理者（受信側）",
        "ユーザーストーリー": "Webサイト経由で新規予約が発生した際、管理者が迅速に気づき対応できる",
        "対象画面/機能": "Reservation作成処理, 通知システム, メール機能, Customer Invoice Page",
        "画面構成と操作プロセスイメージ": "1.予約作成→2.通知発生→3.メール送信→4.管理者確認→5.リンククリック→6.詳細画面表示",
        "詳細種別": "通知, メール送信, PDF添付, カレンダーリンク生成",
        "入力": "reservation_id, lesson_date, customer_name, guest_comment",
        "出力": "メール通知, システム内通知, インボイスPDF添付",
        "処理フロー": "1.Webサイト予約作成トリガー→2.通知データ生成→3.メール送信（PDF添付）→4.システム通知作成→5.全管理者に配信",
        "ビジネスルール": "Webサイト経由予約のみ対象, 全管理者が受信, インボイスPDF必須添付",
        "例外/エラー": "メール送信失敗時の再送処理, PDF生成失敗時の対応, 通知データ不備時の処理",
        "技術的制約": "カレンダーリンクのWeek表示機能（lesson_dateが週最左列）, メール配信システム, PDF生成機能",
        "非機能": "メール送信3分以内, 通知配信1分以内",
        "外部IF/連携先": "メール配信サービス, PDF生成ライブラリ, Stivot Calendar",
        "依存関係": "Customer Invoice Page, Reservation作成機能, 通知システム基盤",
        "優先度": "高",
        "MVP判定": "TRUE",
        "影響範囲": "BE（通知処理）, 外部API（メール）, DB（通知データ）",
        "難易度": "中",
        "リスク": "カレンダーリンク仕様の複雑さ, メール配信の信頼性",
        "ステータス": "未着手",
        "テスト観点": "通知発生条件, メール送信成功/失敗, PDF添付確認, リンク動作,複数管理者配信",
        "Content": content
    }

    result = write_requirement_to_spreadsheet(requirement)
    print(result)