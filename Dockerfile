FROM python:3.11-slim

WORKDIR /code

# Install system deps needed by TensorFlow
RUN apt-get update && apt-get install -y \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 7860

CMD ["gunicorn", "--timeout", "120", "-b", "0.0.0.0:7860", "app:app"]