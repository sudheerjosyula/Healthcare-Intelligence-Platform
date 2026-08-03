from fastapi import FastAPI

app = FastAPI(
    title="Healthcare Intelligence Platform",
    description="Enterprise AI Platform for Clinical Data Engineering",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "application": "Healthcare Intelligence Platform",
        "version": "1.0.0",
        "status": "Running",
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }