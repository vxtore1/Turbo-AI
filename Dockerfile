FROM node:20-alpine
WORKDIR /usr/src/app
COPY frontend/package.json frontend/package-lock.json* ./
RUN npm install || true
COPY frontend ./
EXPOSE 3000
CMD ["npm","run","dev"]
