from flask import Flask, jsonify
from flask_cors import CORS
import random
from datetime import datetime
from model import predict

app = Flask(__name__)
CORS(app)

locations = ["Delhi", "Mumbai", "Dehradun", "Bangalore"]

def generate_transaction():
    location = random.choice(locations)

    return {
        "amount": random.randint(100, 50000),
        "location": location,
        "location_id": locations.index(location) + 1,
        "time": datetime.now().strftime("%H:%M:%S"),
        "hour": datetime.now().hour
    }

@app.route('/')
def home():
    return "Financial Backend Running"


@app.route('/api/transaction')
def get_transaction():
    txn = generate_transaction()

    status = predict(txn)

    return jsonify({
        "amount": txn["amount"],
        "location": txn["location"],
        "time": txn["time"],
        "status": status
    })


@app.route('/api/stats')
def get_stats():
    total = random.randint(50, 150)
    fraud = random.randint(1, 10)

    return jsonify({
        "total_transactions": total,
        "fraud_detected": fraud,
        "fraud_rate": round((fraud / total) * 100, 2)
    })

if __name__ == '__main__':
    app.run(port=5001, debug=True)