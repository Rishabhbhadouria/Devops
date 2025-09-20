FROM node:16-alpine

# ADD . /app

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .
EXPOSE 3000

CMD [ "node","app.js" ]
# ENTRYPOINT [ "npm" ]

# CMD [ "start" ]