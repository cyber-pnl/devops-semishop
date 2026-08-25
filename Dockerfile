# Jour 5 - TP 5.1 | enonce : cours/jour5/04-tp51-conteneuriser-manifests.md | corrige source : cours/jour5/corriges/corrige-04-tp51-conteneuriser-manifests.md
# Progression : durcit le Dockerfile du lab (multi-stage, non-root)

# --- Etage build : dependances dans un venv autonome ---
FROM python:3.12-slim AS build
WORKDIR /app
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt \
    && opentelemetry-bootstrap -a install

# --- Etage runtime : image finale minimale, non-root ---
FROM python:3.12-slim AS runtime
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:$PATH"
WORKDIR /app
COPY --from=build /opt/venv /opt/venv
COPY app ./app
# UID numerique : fonctionne meme sans entree /etc/passwd, et permet
# a runAsNonRoot de verifier que l on n est pas root.
USER 10001
EXPOSE 8085
CMD ["opentelemetry-instrument", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8085"]
