FROM node:lts-alpine

WORKDIR /app

# package.jsonとpackage-lock.jsonをコピー
COPY package*.json ./

# 依存関係のインストール
RUN npm install -g pnpm

RUN pnpm install

# ソースコードをコピー
COPY . .

# 開発サーバー起動（docker-composeのcommandで上書きされますが、念のため記述）
CMD ["npm", "run", "dev", "--", "--host"]
