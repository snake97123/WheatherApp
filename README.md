# WeatherApp

都市名をコマンドラインから受け取り、Open-Meteo から取得した現在の気温、天気コード、風速を表示する学習用アプリです。天気の取得にはインターネット接続が必要です。

以下のコマンドは、`weather.py` と `compose.yaml` があるプロジェクトのルートで実行します。

## Python で実行する

Python 3 と `requirements.txt` に記載された依存パッケージが必要です。

```sh
python3 weather.py Tokyo
```

空白を含む都市名は `python3 weather.py "New York"` のように引用符で囲みます。都市名を省略するとエラーになり、終了コード `2` が返ります。引数の説明は `python3 weather.py --help` で確認できます。

## Docker Compose で実行する

Docker を起動し、次のコマンドを実行します。

```sh
docker compose up -d --build
docker compose exec weather python weather.py Tokyo
```

ソースコードの編集はコンテナ内にも反映されます。作業を終えたら `docker compose down` でコンテナを終了します。

## チェックとテスト

Docker コンテナ内に `requirements-dev.txt` の依存パッケージをインストールして実行します。

```sh
docker compose run --rm weather sh -ec '
    python -m pip install --disable-pip-version-check -r requirements-dev.txt
    python -m ruff check .
    python -m ruff format --check .
    python -m pytest -q
'
```

`test_weather.py` では、座標・天気の取得、検索結果がない場合、HTTP エラーとタイムアウト、CLI の表示と引数不足時の動作を確認します。テスト中の API 呼び出しはモックに置き換えています。
