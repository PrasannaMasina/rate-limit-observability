import os
from fastapi import FastAPI, Request
from loguru import logger
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

from .routes import products, protected

app = FastAPI()

# ---------- Logging ----------
logger.add(
    sink=lambda msg: print(msg, end=""),
    serialize=True,
)

# ---------- Metrics ----------
REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total API requests",
    ["method", "endpoint"],
)

RATE_LIMIT_HITS = Counter(
    "rate_limit_hits_total",
    "Rate limit exceeded",
)

# ---------- Middleware ----------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    REQUEST_COUNT.labels(request.method, request.url.path).inc()

    response = await call_next(request)

    logger.info(
        "request_log",
        method=request.method,
        path=request.url.path,
        status=response.status_code,
    )

    return response


# ---------- Routes ----------
@app.get("/api/status")
def status():
    return {"status": "healthy"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


app.include_router(products.router, prefix="/api")
app.include_router(protected.router, prefix="/api")