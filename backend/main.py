from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from database import traffic_collection
from lstm_model import predict_traffic_lstm
from yolo_api import generate_frames, get_latest_count

import random
from datetime import datetime
import pytz

app = FastAPI()


ist = pytz.timezone("Asia/Kolkata")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_signal(traffic):
    if traffic > 80:
        return "RED"
    elif traffic > 50:
        return "YELLOW"
    else:
        return "GREEN"

def get_vehicle_types():
    return {
        "cars": random.randint(10, 40),
        "bikes": random.randint(5, 25),
        "trucks": random.randint(1, 10)
    }

def generate_explanation(traffic, vehicles):
    reasons = []

    if traffic > 80:
        reasons.append("Very high traffic flow detected")

    if vehicles["cars"] > 30:
        reasons.append("Large number of cars on road")

    if vehicles["trucks"] > 5:
        reasons.append("Heavy vehicle congestion")

    if not reasons:
        reasons.append("Traffic is under normal conditions")

    return reasons

locations = [
    {"name": "Delhi", "lat": 28.61, "lng": 77.23},
    {"name": "Mumbai", "lat": 19.07, "lng": 72.87},
    {"name": "Bangalore", "lat": 12.97, "lng": 77.59},
    {"name": "Dehradun", "lat": 30.31, "lng": 78.03},
]

@app.get("/")
def home():
    return {"message": "Backend working"}



@app.get("/traffic")
def get_traffic():
    try:
        traffic_value = random.randint(20, 100)

        new_data = {
            "road": "Main-Road",
            "traffic_flow": traffic_value,
            "congestion_level": (
                "Low" if traffic_value < 40 else
                "Moderate" if traffic_value < 80 else
                "High"
            ),
            "timestamp": datetime.now(ist)
        }

        traffic_collection.insert_one(new_data)

        data = list(
            traffic_collection.find()
            .sort("timestamp", -1)
            .limit(10)
        )

        result = []
        for item in data:
            result.append({
                "traffic_flow": item["traffic_flow"],
                "timestamp": item["timestamp"].isoformat()
            })

        return result[::-1]

    except Exception as e:
        return {"error": str(e)}



@app.get("/predict-lstm")
def predict_traffic_lstm_api():
    try:
        prediction = predict_traffic_lstm()

        if isinstance(prediction, dict):
            prediction = prediction.get("prediction", 0)

        return {"prediction": float(prediction)}

    except Exception as e:
        return {"error": str(e)}



@app.get("/ai-decision")
def ai_decision():
    try:
        data = list(
            traffic_collection.find()
            .sort("timestamp", -1)
            .limit(1)
        )

        if not data:
            return {
                "decision": "No Data",
                "reason": "No traffic data available",
                "prediction": 0,
                "current": 0
            }

        latest = data[0]
        current_flow = latest.get("traffic_flow", 0)

        if current_flow > 80:
            decision = "Heavy Traffic"
            reason = "High vehicle density detected"
        elif current_flow > 50:
            decision = "Moderate Traffic"
            reason = "Traffic increasing"
        else:
            decision = "Low Traffic"
            reason = "Low vehicle density"

        return {
            "decision": decision,
            "reason": reason,
            "prediction": current_flow,
            "current": current_flow
        }

    except Exception as e:
        return {"error": str(e)}




@app.get("/traffic-advanced")
def traffic_advanced():
    try:
        # latest traffic
        data = list(
            traffic_collection.find()
            .sort("timestamp", -1)
            .limit(1)
        )

        traffic = data[0]["traffic_flow"] if data else random.randint(20, 100)

        vehicles = get_vehicle_types()
        signal = get_signal(traffic)
        explanation = generate_explanation(traffic, vehicles)

        # heatmap
        heatmap = []
        for loc in locations:
            heatmap.append({
                **loc,
                "intensity": random.randint(20, 100)
            })

        return {
            "traffic": traffic,
            "signal": signal,
            "vehicles": vehicles,
            "explanation": explanation,
            "heatmap": heatmap,
            "time": datetime.now(ist).strftime("%H:%M:%S")
        }

    except Exception as e:
        return {"error": str(e)}



@app.get("/video")
def video_feed():
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )


@app.get("/yolo-count")
def yolo_count():
    try:
        return {"vehicles": int(get_latest_count())}
    except:
        return {"vehicles": 0}