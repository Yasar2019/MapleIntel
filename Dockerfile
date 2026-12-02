FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src/ ./src/
RUN python -m pip install --no-cache-dir . \
    && groupadd --gid 10001 mapleintel \
    && useradd --uid 10001 --gid mapleintel --create-home mapleintel \
    && mkdir -p /app/data \
    && chown mapleintel:mapleintel /app/data
USER mapleintel
ENV MAPLEINTEL_DATA_DIR=/app/data
ENTRYPOINT ["mapleintel"]
CMD ["--check"]
