from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import tensorflow as tf
import pickle
from typing import List
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="API de Previsão de Ações - LSTM", description="Tech Challenge Fase 4")

Instrumentator().instrument(app).expose(app)

# Carregar o modelo e o scaler ao iniciar a API [cite: 12]
model = tf.keras.models.load_model('app/lstm_model.keras')
with open('app/model_scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

# Definir o formato dos dados que a API vai receber 
class PriceData(BaseModel):
    prices: List[float] # Deve conter exatamente 60 preços históricos anteriores

@app.get("/")
def home():
    return {"status": "API Online", "modelo": "LSTM - DIS"}

@app.post("/predict")
def predict_next_price(data: PriceData):
    # Validar se o usuário enviou a quantidade correta de dados 
    if len(data.prices) != 60:
        raise HTTPException(status_code=400, detail="A API requer exatamente 60 preços históricos anteriores.")
    
    try:
        # Converter para array e normalizar
        input_data = np.array(data.prices).reshape(-1, 1)
        scaled_input = scaler.transform(input_data)
        
        # Formatar para a entrada da LSTM [1, 60, 1]
        formatted_input = np.reshape(scaled_input, (1, 60, 1))
        
        # Predição 
        prediction_scaled = model.predict(formatted_input)
        
        # Desnormalizar o resultado final
        prediction_final = scaler.inverse_transform(prediction_scaled)
        
        return {
            "predicted_next_price": float(prediction_final[0][0])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))