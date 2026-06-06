---
name: write_to_spreadsheet
description: 確定した機能要件をスプレッドシートに書き込む。ユーザーのOKが出た後にorchestratorが呼び出す。
---

# スプシ書き込みスキル

## 前提
- Google Drive MCPは読み取り専用のため書き込みには使用不可
- サービスアカウントキーを使ったgspread + Google Sheets APIで書き込む
- キーパス: CLAUDE.mdの `サービスアカウントキー` を参照

## インプット
- 確定した機能要件（ドラフト形式）

## 処理手順
1. CLAUDE.md の `SPREADSHEET_ID` `シート名` `サービスアカウントキー` を確認する
2. gspreadで既存データを取得する（以下のコードを参考）
   ```python
   import gspread, warnings
   from google.oauth2.service_account import Credentials
   warnings.filterwarnings('ignore')
   creds = Credentials.from_service_account_file(KEY_PATH, scopes=['https://www.googleapis.com/auth/spreadsheets'])
   ws = gspread.authorize(creds).open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)
   ```
3. 機能名の重複チェック → 一致する行があればユーザーに確認を求める
4. 問題なければ空き行に書き込む

## 書き込みカラム一覧と説明
| カラム | 説明 | 入力例 |
|---|---|---|
| ID | 連番（FR-XXX） | FR-001 |
| 大分類 | 機能のカテゴリ | ユーザー / 予約 / etc. |
| 機能名 | 機能の名称 | ユーザーログイン |
| 概要 | 1行で何をする機能か | Email, パスワードでログイン |
| ロール | 利用するロール | 管理者, 一般ユーザー |
| ユーザーストーリー | 誰がどう使うか | サインアップ済みのユーザーがログイン |
| 対象画面/機能 | どの画面・機能に関わるか | ログイン画面 |
| 画面構成と操作プロセスイメージ | 操作の流れ・画面遷移のイメージ | 認証 |
| 詳細種別 | 処理の種類 | 入力, 認証, リダイレクト |
| 入力 | 入力データ | メールアドレス, パスワード |
| 出力 | 出力・結果 | ダッシュボードリダイレクト |
| 処理フロー | 処理のステップ | 入力→認証→リダイレクト |
| ビジネスルール | 制約・条件 | パスワード8文字以上、英大文字・数字を含む |
| 例外/エラー | エラー時の挙動 | 認証失敗時エラー表示 |
| 技術的制約 | 技術面での制約 | セキュリティログ |
| 非機能 | パフォーマンス等 | 500ms以内 |
| 外部IF/連携先 | 外部システム・API | supabase |
| 依存関係 | 依存する他機能のID | FR-001 |
| 優先度 | 高/中/低 | 高 |
| MVP判定 | MVPに含むか | TRUE / FALSE |
| 影響範囲 | 影響するレイヤー | FE, BE, DB, 外部API |
| 難易度 | 実装難易度 | 高/中/低 |
| リスク | 懸念点 | |
| ステータス | 進捗 | 未着手 / 進行中 / 完了 |
| テスト観点 | テストすべき観点 | 成功、失敗、ロックの観点 |
| 参照 | 関連ドキュメント等 | |
| 備考 | その他 | |

## 完了後
書き込んだ行番号とスプレッドシートのURLをユーザーに報告する。