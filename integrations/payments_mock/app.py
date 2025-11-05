import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI(title="Payments Mock")

@app.post("/payments/initiate")
async def initiate_payment(payload: dict):
    return {"payment_id": 12345, "status": "pending", "redirect_url": "https://mock.pay/3ds"}

@app.post("/webhook")
async def webhook(request: Request):
    event = await request.json()
    # В реальном проекте тут была бы логика обновления заказа в shop
    return JSONResponse({"received": True, "event": event})

if __name__ == "__main__":
    port = int(os.getenv("PORT", "9001"))
    uvicorn.run(app, host="0.0.0.0", port=port)
