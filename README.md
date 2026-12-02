#  簡単行政手続きシステム

行政手続きを簡単に行うためのWebアプリケーションです。質問に答えるだけで、必要な手続きのロードマップを表示し、書類の自動入力もサポートします。

> **注意:** 現在、対応している機能は**引越し**に関する手続きのみとなっています。

## 主な機能

- **オープニング画面** - サービス紹介（質問回答・ロードマップ表示・自動入力）
- **ログイン / アカウント作成** - ユーザー認証
- **手続き一覧** - 行っている手続きの確認
- **手続き申請フロー** - 3ステップでの手続きガイド
  - STEP1: 質問に選択肢から回答
  - STEP2: ロードマップに従って手続きを進める
  - STEP3: 手続き完了

## 技術スタック

- **バックエンド**: Flask 3.x
- **データベース**: MySQL
- **フロントエンド**: HTML, SCSS (libsass でコンパイル)
- **その他**: watchdog（SCSS の自動コンパイル）

## プロジェクト構成

```
team03/
├── app/
│   ├── __init__.py          # Flask アプリケーションのファクトリ
│   ├── db.sql               # データベーススキーマ
│   ├── blueprints/
│   │   ├── main/            # メイン画面（トップ、オープニング、ロードマップ等）
│   │   ├── auth/            # 認証（ログイン、ログアウト）
│   │   ├── account/         # アカウント（新規作成）
│   │   └── procedure/      # 手続き（一覧、フロー）
│   ├── static/
│   │   ├── CSS/
│   │   │   ├── scss/        # SCSS ソース
│   │   │   └── compiled/    # コンパイル済み CSS
│   │   ├── IMAGE/
│   │   └── pdf/
│   └── templates/           # Jinja2 テンプレート
├── config.py                # 設定
├── run.py                   # 起動スクリプト（SCSS 監視付き）
└── requirements.txt
```

## セットアップ

### 1. 必要な環境

- Python 3.11 以上
- MySQL

### 2. インストール

```bash
# リポジトリをクローン
git clone <repository-url>
cd team03

# 仮想環境の作成（共通）
python -m venv .venv
```

**macOS / Linux の場合：**

```bash
# 仮想環境の有効化
source .venv/bin/activate
```

**Windows の場合：**

```bash
# 仮想環境の有効化（コマンドプロンプト）
.venv\Scripts\activate.bat

# 仮想環境の有効化（PowerShell）
.venv\Scripts\Activate.ps1
```

> PowerShell で実行ポリシーエラーが出る場合は、`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` を実行してください。

**依存関係のインストール（共通）：**

```bash
pip install -r requirements.txt
```

※ `.venv` フォルダは Git に含まれていないため、各参加者がローカルで作成する必要があります。

### 3. データベースのセットアップ

`app/db.sql` を参考に MySQL でデータベースとテーブルを作成してください。

### 4. 環境変数（オプション）

| 変数名 | 説明 | デフォルト |
|--------|------|------------|
| SECRET_KEY | Flask のセッション暗号化キー | `secret_key_ecom_site` |

### 5. 起動

```bash
python run.py
```

初回実行時は `.venv` の作成と `pip install -r requirements.txt` を自動で行います。2回目以降はそのまま起動します。

`run.py` は次の処理を行います：

- SCSS の監視と自動コンパイル（変更時に `main.css` を生成）
- Flask 開発サーバーの起動（`http://127.0.0.1:5000`）

## 主なルート

| パス | 説明 |
|------|------|
| `/` | 手続き中（メイン画面） |
| `/opening` | オープニング・ランディング画面 |
| `/login` | ログイン |
| `/new-account` | アカウント作成 |
| `/roadmap` | ロードマップ |
| `/question` | 質問画面 |
| `/compleate` | 完了画面 |
| `/procedure/` | 手続き一覧 |
| `/procedure/flow` | 手続き申請フロー |

## SCSS の開発

- ソース: `app/static/CSS/scss/`
- エントリーポイント: `main.scss`
- 出力: `app/static/CSS/compiled/main.css`

`run.py` 起動時は SCSS の変更を自動検知してコンパイルします。手動コンパイルが必要な場合は、libsass を直接使用してください。

## ライセンス

このプロジェクトのライセンスは各チームの規定に従います。

## 画面
このアプリケーションはiPhone16での使用を想定しています。
iPhone16の画面比率は393px/852pxです。