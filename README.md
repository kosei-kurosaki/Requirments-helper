# yoken_ai — 機能要件定義システム

Claude Code を使って、チャット形式で機能要件を定義し、Googleスプレッドシートに自動書き込みするシステムです。

---

## 動作概要

```
ユーザーが要件を雑に話す
    ↓
orchestrator が要件ドラフトを生成
    ↓
必要に応じてレビュアー（UX/セキュリティ/工数など）が並列レビュー
    ↓
ユーザーFB → 修正 → 最終確認
    ↓
Googleスプレッドシートに書き込み
```

使い方はシンプルです。Claude Code を起動して「〇〇機能を追加したい」と話しかけるだけで、あとはClaude がプロセスを進めます。

---

## セットアップ手順

### 1. Claude Code のインストール

```bash
npm install -g @anthropic-ai/claude-code
```

### 2. Anthropic API キーの設定

[Anthropic Console](https://console.anthropic.com/) でAPIキーを取得し、環境変数にセット。

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

または `~/.zshrc` / `~/.bashrc` に追記して永続化。

### 3. Python 依存パッケージのインストール

スプレッドシート書き込みに使用。

```bash
pip install gspread google-auth
```

### 4. Googleスプレッドシートの準備

スプシ書き込みにはGCPサービスアカウントが必要です。

1. [Google Cloud Console](https://console.cloud.google.com/) でプロジェクトを作成
2. 「APIとサービス」→「ライブラリ」で **Google Sheets API** を有効化
3. 「IAMと管理」→「サービスアカウント」でサービスアカウントを作成
4. サービスアカウントのJSONキーをダウンロードし、プロジェクト外の安全な場所に保存
5. 書き込み先のGoogleスプレッドシートを作成し、そのサービスアカウントのメールアドレスを **編集者** として共有

### 5. CLAUDE.md の設定を更新

`CLAUDE.md` の以下の箇所を自分の環境に合わせて書き換えてください。

```
## スプレッドシート書き込み先
- SPREADSHEET_ID: ← スプシのURLから取得（/d/XXXXX/edit のXXXXX部分）
- シート名: ← 書き込むシート名（デフォルト: 機能要件一覧）
- サービスアカウントキー: ← 手順4でダウンロードしたJSONのパス
```

### 6. コンテキストファイルの差し替え

`context/` 配下のファイルはすべて **自社プロジェクト用に書き換えてください**。Claudeはこれらを読んで要件を生成します。

| ファイル | 内容 | 必須 |
|---|---|---|
| `context/project_def.md` | プロジェクト概要・技術スタック・ロール定義など | ◎ |
| `context/glossary.md` | プロジェクト固有の用語集 | ◎ |
| `context/screens.md` | 画面一覧と各画面の概要 | ○ |
| `context/workflow.md` | 業務フロー・ユーザーの操作フロー | ○ |
| `context/guidelines.md` | UI/UXガイドライン | - |

`context/Screen_images_from_figma/` には対応する画面のFigmaスクリーンショットを配置してください。`screens.md` にパスが記載されています。不要なら画像フォルダを削除し、`screens.md` から画像パスの記載も削除してください。

---

## 使い方

```bash
cd yoken_ai
claude
```

Claude Code が起動したら、日本語で要件を話しかけてください。

```
例：「ユーザーが予約をキャンセルできる機能を追加したい」
```

あとはClaude の質問に答えながら進めるだけです。最終確認でOKを出すと、スプシに自動書き込みされます。

---

## ファイル構成

```
yoken_ai/
├── CLAUDE.md                    # システム設定（スプシID・キーパスなど）
├── context/
│   ├── project_def.md           # プロジェクト定義（要差し替え）
│   ├── glossary.md              # 用語集（要差し替え）
│   ├── screens.md               # 画面一覧（要差し替え）
│   ├── workflow.md              # ワークフロー（要差し替え）
│   ├── guidelines.md            # UIガイドライン（要差し替え）
│   ├── requirements_template.md # 要件カラム定義（基本そのままでOK）
│   └── Screen_images_from_figma/ # 画面画像（要差し替え）
└── .claude/
    ├── agents/                  # サブエージェント定義
    │   ├── orchestrator.md      # 全体統括
    │   ├── ux_reviewer.md       # UI/UXレビュー
    │   ├── security_reviewer.md # セキュリティレビュー
    │   ├── cost_reviewer.md     # 工数レビュー
    │   ├── performance_reviewer.md # パフォーマンスレビュー
    │   └── workflow_reviewer.md # ワークフローレビュー
    └── skills/
        ├── draft_requirements/  # ドラフト生成
        ├── revise_requirements/ # ドラフト修正
        └── write_to_spreadsheet/ # スプシ書き込み
```

---

## クライアントへの引き渡しチェックリスト

- [ ] `ANTHROPIC_API_KEY` を自分のものに設定した
- [ ] GCPサービスアカウントを作成し、JSONキーを取得した
- [ ] 書き込み先Googleスプレッドシートを作成し、サービスアカウントを共有した
- [ ] `CLAUDE.md` の `SPREADSHEET_ID` / `サービスアカウントキー` パスを更新した
- [ ] `context/` 配下のファイルをすべて自社プロジェクト用に書き換えた
- [ ] `context/Screen_images_from_figma/` を自社の画面画像に差し替えた（または削除した）
- [ ] `pip install gspread google-auth` を実行した

---

## 注意事項

- サービスアカウントのJSONキーは **絶対にGitにコミットしないでください**。`.gitignore` に追加することを推奨します。
- `CLAUDE.md` に記載のキーパスはプロジェクトディレクトリ外を参照することを推奨します（誤ってコミットするリスクを下げるため）。
- APIの利用料金はAnthropicアカウントに紐づくため、クライアントは自分のAPIキーを使ってください。
