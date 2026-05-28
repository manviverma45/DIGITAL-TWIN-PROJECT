import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def predict_traffic_arima(data):

    
    if len(data) < 5:
        return None

   
    values = [item["traffic_flow"] for item in data]

    try:
      
        model = ARIMA(values, order=(2,1,2))
        model_fit = model.fit()

     
        prediction = model_fit.forecast(steps=1)

        return int(prediction[0])

    except Exception as e:
        print("ARIMA Error:", e)
        return None