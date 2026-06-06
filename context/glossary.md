# Stivot 用語集

## プロジェクト関連

### Stivot

**定義**: スキースクールのオペレーション管理システム
**このプロジェクトでの意味**: FES向けに構築されたが、将来的にSaaS化を目指す基盤
**注意**: 単なる予約管理ではなく、請求・給与・スケジュールを統合したシステム

---

### 2.5期

**定義**: ベータ運用フェーズ
**意味**: 他スクール導入前に、実運用を通じて仕様を再定義する期間
**注意**: 完成版ではなく、改善前提の状態

---

### FES

**定義**: ニセコのスキースクール（クライアント）
**役割**: 実運用主体かつ仕様決定者

---

### ZA（Zepto AI）

**定義**: 開発会社
**役割**: 実装主体

---

### DV

**定義**: PM会社
**役割**: 要件定義・レビュー担当

---

## コア業務概念

### Reservation（予約）

**定義**: 顧客のレッスン申込単位
**意味**: 売上・給与・スケジュールの起点となるデータ
**注意**: 単なる予定ではなく「金銭情報を持つ」

---

### Reservation Sheet

**定義**: Reservationを作成・編集するためのUIコンポーネント
**挙動**: 画面右側からスライドして表示されるレイヤーUI
**使用箇所**:

* 新規Reservation作成時
* Customer Invoice(booking invoice) PageでのEdit時
  **注意**: 新規作成と編集で同一コンポーネントを使用

---

### Booking Invoice（請求書）

**定義**: 支払い単位のデータ
**意味**: 複数のReservationをまとめる単位
**注意**: Reservationと1対1ではない。Customer Invoiceと呼ぶことも。

---

### Reservation Status

**定義**: 予約の支払い状態

* Draft
* Quotation
* Incomplete
* Reserved（エージェント経由）
* Invoice
* Deposit
* Paid
* Canceled
* Voucher

**注意**:

* Reserved = 支払い完了ではない
* Invoice = エージェント請求確定状態

---

### Calendar（Instructor Calendar）

**定義**: インストラクターのスケジュール管理画面
**意味**: アサイン操作の中心
**注意**: 表示ではなく「割当ロジック」が本質

---

### Assignment（アサイン）

**定義**: ReservationのItemをインストラクターに紐づける操作
**構造**: Reservationは複数のItemを持つ。アサインはReservation単位ではなくItem単位で行われる。各ItemがAssigned_instructorフィールドを持ち、これがnullの場合がUnassigned状態
**注意**: 給与計算に直接影響する。同一Reservation内でItemごとに異なるインストラクターをアサインすることが可能

---

### Unassigned

**定義**: Assigned_instructorがnullのItem
**意味**: カレンダー右側のUnassigned列に表示される。アサインが必要な調整待ち状態
**注意**: Reservation単位ではなくItem単位の状態

---

### TBD（インストラクター）

**定義**: 担当インストラクターが未確定の状態を表す選択肢
**意味**: Reservation作成時にイントラが決まっていない場合に必ず選択する
**挙動**:
* Webフォーム経由の予約は自動的にTBDがセットされる
* 管理者が手動作成する場合もTBDを必ず選択しなければならない（未選択での作成不可）

---

## UI / 操作関連

### New（新規作成）

**定義**: 各種データを新規作成するためのUI操作
**挙動**:

* 右上ボタンから「Reservation」「Event」「Assistant」を選択可能
* 画面遷移せず、レイヤーオーバーで作成される

---

### + New Reservationボタン

**定義**: Reservation作成専用のグローバルボタン
**挙動**:

* すべての画面の左上に常時表示される
* クリックするとReservation Sheetが表示される
  **注意**: ページ依存ではない共通UI

---

## 請求・給与関連

### Billing

**定義**: 請求管理機能全体

* Instructor
* Agent
* Referral

---

### Instructor Invoice

**定義**: インストラクターへの給与明細

**ステータス**

* Draft
* Sharable
* Shared
* Approved
* Paid

**注意**: 管理者とインストラクターの両方の承認が必要。

---

### Agent Invoice

**定義**:
Agentとは。顧客の代わりに支払いを行う業者
Agent Invoiceとは、顧客から代金を受け取っているため、Agent Commissionを差し引いた額をFESが各Agentに月末に請求をするための請求書
**注意**: 顧客とは別の存在。

---

### Referrer Invoice

**定義**: 
Referrerとは、顧客紹介のみを行う業者で、支払いは発生するが、集金はしない。
Referrer invoiceとは、Referrerに、リファラル料をFESがお支払いするための支払い書。
**注意**: インストラクター間によるお客さんの紹介(Internal Referral)と区別するために、External Referral と呼ぶこともある。

---

## 収益・報酬ロジック

### Commission

**定義**: 売上に対する報酬割合。

#### Instructor Commisison
**定義** レッスンやガイドに対する報酬割合。

#### Addon Commisison
**定義** レッスンやガイドアイテムに付随する"アドオン(addon)"の、イントラの取り分。 

#### Referral Commisison
**定義** 紹介料。イントラ同士の紹介(Internal Referral, Instructro Referral)

#### Agent Commisison
**定義** Agentに対する報酬割合。

---

### FES Commission

**定義**: 運営側の利益
**計算**: 売上 − インストラクター報酬

---

### Commission Cap

**定義**: FESの利益上限
**意味**: 上限到達後はインストラクターが100%受け取る
**注意**: 売上上限ではない

---

### OBP（不明）

**定義**: インストラクター自身が獲得した予約（推測）
**注意**: 正式定義は要確認

---

## 特殊ロジック

### エージェントマージン

**定義**: Agent経由予約で差し引かれる割合（例:10%）

---

### インストラクター間紹介料

**定義**: インストラクター間での顧客紹介手数料（例:10%）
**注意**: 報酬から追加で差し引かれる

---

### Add-on

**定義**: 追加オプション料金
**特徴**: 固定額で報酬計算される
**注意**: 通常のItemと計算方法が異なる

---

### Item

**定義**: レッスンなどの商品単位
**意味**: 価格・カテゴリ・報酬計算の基礎

---

## ユーザー関連

### Customer

**定義**: サービス利用者
**注意**: 支払者とは限らない（Agentが存在）

---

### Instructor

**定義**: レッスン提供者
**意味**: 労働者かつ売上生成主体

---

### Manager（管理者）

**定義**: システム操作主体
**例**: 尾崎さん
**権限**: 最大

---

## 画面仕様補足

### Customer Invoice (booking invoice) Page

**定義**: 顧客向け請求書の詳細画面
**機能**:

* PDF確認
* 支払い状態管理
* メール送信

**編集仕様**:

* 「Edit」ボタン押下でReservation Sheetが表示される
* 新規作成時と同一UIで編集する

---

## システム補助概念

### Notification

**定義**: システム内イベント通知

---

### Dashboard

**定義**: データ可視化画面
**注意**: 業務処理には関与しない

---

### Off Request

**定義**: 休暇申請
**意味**: スケジュール制約条件

---
### Season
**定義**: 11月から翌5月まで
**意味**: 一つのウィンターシーズン。


---
## 重要ルール（AI・開発前提）
　
* Reservationは「スケジュール + 金銭」の複合データ

* Agentの存在により「顧客＝支払者」ではない

* 報酬計算の基本順序

  1. エージェントマージン控除
  2. Commission適用
  3. 紹介料控除
  4. Commission Cap判定

* Add-onは別計算

* Reservation Sheetは「作成・編集共通UI」

* ステータスは業務フローそのもの

* Reservation作成時はイントラ（TBD含む）の選択が必須。未選択での作成不可

* Webフォーム経由の予約はイントラが自動でTBDにセットされる

---
