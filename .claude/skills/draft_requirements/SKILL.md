---
name: draft_requirements
description: ユーザーの雑な要件インプットから機能要件ドラフトと改善提案を生成する。orchestratorがStep1で呼び出す。
---

# ドラフト作成スキル

## 参照ファイル
- context/requirements_template.md
- context/glossary.md

## 処理
1. requirements_template.md のカラム一覧をすべて埋める
2. 「レビュアーと担当カラムの対応」の列は空欄のままでOK（各レビュアーが埋める）
3. IDは既存スプシの最終行+1で採番（不明な場合は「要確認」）
4. 改善提案を2〜3個追加する


### 改善提案
- （ユーザー要件より良くなりそうな点を2〜3個、簡潔に）

## 注意
- 不明点は推測で埋めない。「要確認」と記載する
- 用語は glossary.md に従う