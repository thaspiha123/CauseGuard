from fastapi import FastAPI

app = FastAPI(title="ClauseGuard AI Service")


@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-service"}