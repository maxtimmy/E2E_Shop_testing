import os
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Shipping Mock")

@app.post("/rates")
async def rates(payload: dict):
    return {"carrier":"mock-shipping","service":"standard","price":7.99,"currency":"EUR"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", "9002"))
    uvicorn.run(app, host="0.0.0.0", port=port)
