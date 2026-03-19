FROM python:3.13-slim

WORKDIR /fetch_api

COPY requirements.txt .

RUN python3 pip install -r requirements.txt

COPY . .

CMD ["python", "hh_ru.py"]
