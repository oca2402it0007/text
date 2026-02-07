# 教科書ライブラリ（サンプル）

このリポジトリはローカルで教科書を保管できる簡易ウェブアプリ（Flask）です。

主要ファイル:

- [app.py](app.py): Flask アプリ本体
- [templates](templates): HTML テンプレート
- [requirements.txt](requirements.txt): 依存パッケージ

使い方（ローカル）:

```bash
# 仮想環境作成（推奨）
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# アプリ起動
python app.py

# ブラウザで開く
# http://localhost:5000
```

ファイルは `uploads/` に保存されます。開発用の簡易実装なので、本番展開や認証、アクセス制御、ファイルウイルスチェック等は実装されていません。

拡張案: 検索、タグ、ユーザー認証、外部ストレージ（S3）連携 など。
