FROM python:3.15-slim 

# コンテナ内の /app/weather.py を実行する例
# docker compose exec weather python weather.py Tokyo
WORKDIR /app

# ローカルファイルをDocker内のディレクトリにコピーしている。
COPY requirements.txt /tmp/requirements.txt

RUN python -m pip install --no-cache-dir -r /tmp/requirements.txt
