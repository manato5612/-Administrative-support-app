# SCSS モジュール構成

## フォルダ構成

```
scss/
├── main.scss           # エントリーポイント
├── abstracts/          # 変数・関数・ミックスイン
├── base/               # リセット・基本スタイル
├── layout/             # 共通レイアウト
├── components/         # 再利用可能なUIパーツ
└── pages/              # ページ別スタイル
```

## コンパイル方法

SCSS を編集した後、以下のコマンドで CSS にコンパイルしてください：

```bash
# sass をインストール（初回のみ）
npm install -g sass

# コンパイル
sass app/static/css/scss/main.scss app/static/css/compiled/main.css

# 監視モード（変更を自動コンパイル）
sass --watch app/static/css/scss/main.scss:app/static/css/compiled/main.css
```

## HTML での読み込み

```html
<link rel="stylesheet" href="{{ url_for('static', filename='css/compiled/main.css') }}">
```
