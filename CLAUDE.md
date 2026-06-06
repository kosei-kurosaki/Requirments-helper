# プロジェクト概要
既存システムのアップデートプロジェクト。UI/UX改善・機能追加が主目的。

## 共通ルール
- 回答は端的に。冗長な説明・長文禁止
- 会話ベースで進める。レポート形式にしない
- 不明点はすぐ確認。推測で進めない

## コンテキストファイル（全Agent共通で必要なもの）
- context/glossary.md       # 用語集
- context/project_def.md    # プロジェクト定義書

## コンテキストファイル（用途別）
| ファイル | 読むAgent |
|---|---|
| context/screens.md   | orchestrator, ux_reviewer |
| context/workflow.md  | orchestrator, workflow_reviewer |
| context/guidelines.md | ux_reviewer |

## スプレッドシート書き込み先
- SPREADSHEET_ID: 1obHa43wSXOkUE7mON40ZCgiCQjVmjzyLPREiDOS_IWE
- シート名: 機能要件一覧
- サービスアカウントキー: `../yoken_ai_spreadsheed_key_json/requirementswriter_spreadsheet_key.json`
- 書き込み方法: Google Drive MCPは書き込み不可。gspread + サービスアカウントで直接API呼び出し