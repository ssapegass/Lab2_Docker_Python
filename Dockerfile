FROM python:3.12-slim-bookworm

ENV APP_DIR=/ssapegass 
WORKDIR ${APP_DIR}

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY translator.py .

CMD ["python", "translator.py"]