す#!/usr/bin/env python3
"""
レビュー済み機能要件をスプレッドシートに書き込む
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
    key_path = "../yoken_ai_spreadsheed_key_json/requirementswriter_spreadsheet_key.json"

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

    # ヘッダー確認
    headers = worksheet.row_values(1)
    print(f"スプレッドシートのヘッダー: {headers}")

    # データを準備（IDは除外、スプレッドシートに追加時に自動採番される想定）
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
        requirement_data.get("テスト観点", "")
    ]

    # 新しい行を追加
    worksheet.append_row(row_data)

    return f"機能要件 '{requirement_data.get('機能名')}' をスプレッドシートに書き込みました"

if __name__ == "__main__":
    # FR-001: 登録済みユーザー選択の即時追加
    requirement_001 = {
        "大分類": "請求",
        "機能名": "メール送信時の登録済みユーザー選択改善",
        "概要": "Reservation の Customer Invoice Page において、名前選択時に即座に宛先リストへ追加し、+ Addボタンを廃止する",
        "ロール": "管理者",
        "ユーザーストーリー": "管理者が請求書メールの宛先を設定する際、登録済みユーザーを選択するだけで自動的に宛先リストに追加される",
        "対象画面/機能": "Customer Invoice Page / メール送信機能",
        "画面構成と操作プロセスイメージ": "ドロップダウンから名前選択→即時追加→選択欄リセット→複数人連続追加可能→追加済みユーザーのグレーアウト表示",
        "詳細種別": "UI操作改善、入力",
        "入力": "登録済みユーザー選択（ドロップダウン）",
        "出力": "宛先リストへの即時追加、選択欄の初期化、重複候補のグレーアウト表示",
        "処理フロー": "①ユーザー選択 → ②宛先リスト即時追加 → ③選択欄リセット → ④重複候補グレーアウト",
        "ビジネスルール": "追加済みユーザーは選択候補からグレーアウト・重複追加不可、同一メールアドレスの重複チェック",
        "例外/エラー": "重複選択時のアラート表示、選択候補が0件の場合の表示",
        "技術的制約": "フロントエンド状態管理、ユーザー検索API、メールアドレスの一意性確保",
        "非機能": "選択から追加まで200ms以内、ドロップダウン表示500ms以内",
        "外部IF/連携先": "既存ユーザーデータベース、メール送信システム",
        "依存関係": "FR-002",
        "優先度": "高",
        "MVP判定": "TRUE",
        "影響範囲": "FE",
        "難易度": "低",
        "リスク": "既存メール送信機能への影響（軽微）、ユーザビリティ向上効果大",
        "ステータス": "未着手",
        "テスト観点": "正常選択・追加、重複選択防止、選択欄リセット、グレーアウト表示、複数人連続追加"
    }

    # FR-002: 任意メールアドレス直接入力
    requirement_002 = {
        "大分類": "請求",
        "機能名": "メール送信時の任意アドレス直接入力",
        "概要": "登録済みユーザー以外への送信のため、任意メールアドレスを直接入力して宛先リストへ追加できる",
        "ロール": "管理者",
        "ユーザーストーリー": "管理者が未登録の関係者にも請求書メールを送信したい場合、メールアドレスを直接入力して追加できる",
        "対象画面/機能": "Customer Invoice Page / メール送信機能",
        "画面構成と操作プロセスイメージ": "テキスト入力欄にメールアドレス入力→Enterキーまたは「直接追加」ボタンで追加→バリデーション実行→重複時アラート表示",
        "詳細種別": "入力、検証",
        "入力": "任意のメールアドレス（テキスト）、確定アクション（Enter/ボタンクリック）",
        "出力": "バリデーション結果、宛先リストへの追加、エラーアラート表示",
        "処理フロー": "①メール入力 → ②形式検証 → ③重複確認 → ④リスト追加（Enterキーまたは「直接追加」ボタン）",
        "ビジネスルール": "メール形式検証必須、重複時はアラート表示・追加不可、有効なメールアドレス形式のみ受け付け",
        "例外/エラー": "無効なメール形式時のエラー表示、重複追加時のアラート、空入力時の警告",
        "技術的制約": "メールアドレス形式検証（RFC準拠）、重複チェック機能、入力値サニタイゼーション",
        "非機能": "バリデーション100ms以内、エラー表示即時",
        "外部IF/連携先": "メール形式検証ライブラリ、メール送信システム",
        "依存関係": "FR-001",
        "優先度": "高",
        "MVP判定": "TRUE",
        "影響範囲": "FE",
        "難易度": "低",
        "リスク": "バリデーション漏れによる無効メール送信（軽微）、ユーザビリティ向上効果大",
        "ステータス": "未着手",
        "テスト観点": "有効メール形式、無効メール形式、重複チェック、Enter/ボタン双方での追加、エラー表示"
    }

    # 両方の要件を書き込み
    print("FR-001を書き込み中...")
    result_001 = write_requirement_to_spreadsheet(requirement_001)
    print(result_001)

    print("\nFR-002を書き込み中...")
    result_002 = write_requirement_to_spreadsheet(requirement_002)
    print(result_002)

    print("\n✅ レビュー済み要件の書き込み完了")