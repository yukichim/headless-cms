FROM python:3.11-slim

ENV PYTHONUNBUFFERED 1
ENV PYTHONDONTWRITEBYTECODE 1

WORKDIR /app

# 依存関係ファイルのコピーとインストール
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# プロジェクトファイルのコピー
COPY . /app/

# サーバー起動
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
