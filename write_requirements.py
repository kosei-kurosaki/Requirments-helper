#!/usr/bin/env python3
import gspread
import warnings
from google.oauth2.service_account import Credentials

# 警告を非表示
warnings.filterwarnings('ignore')

# 設定
SPREADSHEET_ID = "1obHa43wSXOkUE7mON40ZCgiCQjVmjzyLPREiDOS_IWE"
SHEET_NAME = "機能要件一覧"
KEY_PATH = "/Users/kosei/Desktop/キャリア系/Dive/FESシステム開発/stivot/stivot2.5-projects/yoken_ai_spreadsheed_key_json/requirementswriter_spreadsheet_key.json"

# 要件データ（シート順序に合わせて整理）
requirements = [
    ["", "", "", "", "", "FR-001", "UI/UX改善", "New Eventボタン統一", "カレンダー右上の「+ New Event」「+ New Assistant」ボタンを「+ New Event」に統一", "管理者、インストラクター", "ユーザーがカレンダーでイベント系の予定を作成する際、統一されたボタンからアクセスしたい", "Instructor Calendar", "カレンダー右上に「+ New Event」ボタンのみ表示", "UI変更", "ボタンクリック", "イベント種別選択UI表示", "ボタンクリック→種別選択画面表示", "既存の+ New Assistantは廃止し「+ New Event」に統合", "なし", "既存ボタンのロジック統合が必要", "なし", "なし", "FR-002", "高", "TRUE", "FE", "低", "既存機能への影響確認が必要", "未着手", "ボタン表示確認、既存機能の動作確認", "なし", "なし"],
    ["", "", "", "", "", "FR-002", "UI/UX改善", "イベント種別選択機能", "New Event押下後、アシスタント/ストーク/ワークショップ/イベントから種別を選択", "管理者、インストラクター", "ユーザーがイベント種別を選択して該当するアイテムリストを表示したい", "Instructor Calendar、イベント種別選択モーダル", "1. + New Eventボタン押下 → 2. 4種別選択ボタン表示 → 3. 種別選択 → 4. 選択種別のアイテム一覧表示", "入力、表示", "種別選択（アシスタント/ストーク/ワークショップ/イベント）", "選択種別のアイテムリスト表示", "種別選択→DB検索→アイテムリスト表示", "種別は単一選択必須", "該当アイテムが存在しない場合の表示対応", "なし", "なし", "なし", "FR-001, FR-003", "高", "TRUE", "FE, BE", "中", "なし", "未着手", "各種別の選択確認、種別切り替え時のアイテムリスト更新確認", "なし", "なし"],
    ["", "", "", "", "", "FR-003", "データ表示", "種別別アイテム表示", "選択した種別のTypeに合ったアイテムを一覧表示", "管理者、インストラクター", "ユーザーが選択した種別に合ったアイテムから選択してイベントを作成したい", "イベント作成レイヤーUI", "種別選択後、該当アイテムをリスト表示し選択可能", "データ取得、表示", "選択された種別Type", "該当種別のアイテムリスト", "種別取得→DB検索→アイテム表示", "Typeが一致するアイテムのみ表示", "該当アイテムなしの場合空リスト表示", "なし", "なし", "なし", "FR-002, FR-004", "高", "TRUE", "FE, BE, DB", "中", "なし", "未着手", "種別ごとのアイテム表示確認、空リスト時の表示確認", "なし", "なし"],
    ["", "", "", "", "", "FR-004", "入力機能", "Others自由記述入力", "アイテム選択の代わりに自由記述でイベント内容を入力可能", "管理者、インストラクター", "ユーザーが既存アイテムにない内容でイベントを作成したい", "イベント作成レイヤーUI", "アイテムリスト最下部に「Others」選択肢、選択時テキスト入力欄表示", "入力", "自由記述テキスト", "入力内容でイベント作成", "Others選択→テキスト入力欄表示→入力→イベント作成", "自由記述は必須入力（1文字以上500文字以内）、HTMLタグ・スクリプトタグ禁止", "空入力時・文字数超過時・禁止文字入力時のエラー表示", "なし", "なし", "なし", "FR-003", "高", "TRUE", "FE, BE, DB", "低", "なし", "未着手", "Others選択→入力欄表示確認、各種バリデーション確認、入力内容でのイベント作成確認", "なし", "なし"],
    ["", "", "", "", "", "FR-005", "UI/UX改善", "ページ名称変更（Workshop Index→Event Index）", "Workshop IndexページをEvent Indexに名称変更し、表記統一を図る", "管理者", "管理者がイベント系の統一した名称でシステムを利用したい", "Workshop Index（Event Index）", "ページタイトル・ナビゲーション表示名をEvent Indexに変更", "表示変更", "なし", "Event Index表示", "ページ表示時の名称変更", "機能は変更せず名称のみ変更", "なし", "なし", "なし", "なし", "なし", "中", "TRUE", "FE", "低", "なし", "未着手", "ナビゲーション・ページタイトルの表示確認", "なし", "なし"]
]

def main():
    try:
        # 認証とスプレッドシート取得
        creds = Credentials.from_service_account_file(
            KEY_PATH,
            scopes=['https://www.googleapis.com/auth/spreadsheets']
        )
        gc = gspread.authorize(creds)
        ws = gc.open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)

        # 現在の行数を取得（新しい行に追加）
        all_values = ws.get_all_values()
        start_row = len(all_values) + 1

        # 各要件を書き込み
        for i, req_data in enumerate(requirements):
            row_num = start_row + i
            ws.update(f"A{row_num}:AF{row_num}", [req_data])
            print(f"FR-00{i+1} を {row_num}行目に書き込み完了")

        print(f"\n✅ 全5件の要件をスプレッドシートに書き込み完了")
        print(f"📊 スプレッドシート: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}")
        print(f"📝 シート名: {SHEET_NAME}")
        print(f"📍 書き込み範囲: {start_row}-{start_row+4}行目")

    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")

if __name__ == "__main__":
    main()