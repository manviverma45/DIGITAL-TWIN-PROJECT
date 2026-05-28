from fastapi import FastAPI, WebSocket
import random, asyncio
from datetime import datetime
from model import predict

app = FastAPI()

locations = ["Delhi", "Mumbai", "Bangalore", "Dehradun"]

def generate_transaction():
    location = random.choice(locations)
    return {
        "amount": random.randint(100, 50000),
        "location": location,
        "location_id": locations.index(location) + 1,
        "time": datetime.now().strftime("%H:%M:%S"),
        "hour": datetime.now().hour
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            txn = generate_transaction()
            result = predict(txn)

            await websocket.send_json({
                "amount": txn["amount"],
                "location": txn["location"],
                "time": txn["time"],
                "status": result["status"],
"risk": result["risk"],
"models": result.get("models", {
    "isolation_forest": "Normal",
    "svm": "Normal",
    "autoencoder": "Normal"
})
            })

            await asyncio.sleep(2)

    except:
        print("Client disconnected")