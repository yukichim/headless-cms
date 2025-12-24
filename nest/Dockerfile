FROM node:lts-alpine

WORKDIR /app

RUN npm init -y

RUN npm install -g pnpm

# NestJS CLIのグローバルインストール（必要に応じて）
RUN npm i -g @nestjs/cli

COPY package*.json ./

RUN pnpm install

COPY . .

CMD ["npm", "run", "start:dev"]
