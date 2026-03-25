"""
API FastAPI pour les prédictions de modèles de machine learning.
Fournit des endpoints pour faire des prédictions en temps réel.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import joblib
import numpy as np
from api.schemas import PredictionRequest, PredictionResponse
import os

app = FastAPI(title="Machine Learning API", version="1.0")

# Charge le modèle entraîné
MODEL_PATH = "models/Linear_Regression.pkl"

try:
    model = joblib.load(MODEL_PATH)
    print(f"Modèle chargé depuis {MODEL_PATH}")
except FileNotFoundError:
    print(f"Modèle non trouvé à {MODEL_PATH}")
    model = None

@app.get("/")
def root():
    """Endpoint racine avec informations sur l'API."""
    return {
        "message": "Bienvenue sur l'API Machine Learning",
        "endpoints": {
            "predict": "/predict",
            "health": "/health",
            "web": "/web"
        }
    }

@app.get("/health")
def health():
    """Vérification que l'API est active."""
    return {"status": "API est active"}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    """Fait une prédiction avec le modèle entraîné."""
    if model is None:
        raise HTTPException(status_code=500, detail="Modèle non chargé")
    
    try:
        features = np.array(request.features).reshape(1, -1)
        prediction = model.predict(features)[0]
        
        return PredictionResponse(
            prediction=float(prediction),
            confidence=0.95
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/web")
def get_web_interface():
    """Retourne l'interface web pour les prédictions."""
    return FileResponse("web/index.html", media_type="text/html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
