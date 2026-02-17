FROM node:18

WORKDIR /app

ADD package.json .
RUN npm install

ADD . .

ENTRYPOINT [ "node" ]
CMD [ "server.js"]
