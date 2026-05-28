import numpy as np
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler
from database import traffic_collection

model = load_model("lstm_model.h5", compile=False)

def predict_traffic_lstm():
    try:
        
        data = list(
            traffic_collection.find()
            .sort("timestamp", -1)
            .limit(20)
        )

        
        if len(data) < 10:
            return {"prediction": 0}

       
        values = [item["traffic_flow"] for item in reversed(data)]

        values = np.array(values).reshape(-1, 1)

       
        scaler = MinMaxScaler(feature_range=(0, 1))
        scaled = scaler.fit_transform(values)

       
        X = []
        for i in range(10, len(scaled)):
            X.append(scaled[i-10:i])

        X = np.array(X)

      
        last_sequence = X[-1].reshape(1, 10, 1)

        
        prediction = model.predict(last_sequence)

        
        prediction = scaler.inverse_transform(prediction)

        return {"prediction": int(prediction[0][0])}

    except Exception as e:
        return {"error": str(e)}