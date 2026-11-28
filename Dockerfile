FROM python:3.15-slim 

# コンテナ内の作業ディレクトリを設定している。以下のコマンドを実行した時、app/wheather.pyが実行される
# docker compose exec weather python weather.py
WORKDIR /app

# ローカルファイルをDocker内のディレクトリにコピーしている。
COPY requirements.txt /tmp/requirements.txt

RUN python -m pip install --no-cache-dir -r /tmp/requirements.txt
