# syntax=docker/dockerfile:1
FROM python:3.11-slim

RUN apt-get update \
  && apt-get install -y --no-install-recommends pandoc ca-certificates \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Сначала копируем ВСЁ, что нужно для сборки пакета
COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir -U pip \
  && pip install --no-cache-dir .

ENTRYPOINT ["opennlp-docs-md"]