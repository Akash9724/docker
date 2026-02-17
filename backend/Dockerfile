FROM python:3.11-slim

WORKDIR /app

ADD requirements.txt .

RUN pip install -r requirements.txt

ADD . .

ENTRYPOINT [ "python" ]

CMD [ "app.py"]
