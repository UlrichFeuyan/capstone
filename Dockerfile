FROM python:3.11-slim

WORKDIR /app

# Dépendances système pour WeasyPrint
RUN apt-get update && apt-get install -y \
    build-essential \
    python3-dev \
    libcairo2 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf2.0-0 \
    libffi-dev \
    shared-mime-info

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .
COPY migrations/ /migrations

RUN chmod +x startup.sh
CMD ["./startup.sh"]
