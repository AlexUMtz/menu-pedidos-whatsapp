from fastapi import FastAPI

app = FastAPI(title="Menú y pedidos por WhatsApp")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
