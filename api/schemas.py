"""
Schémas de validation pour l'API FastAPI.
Définit la structure des requêtes et réponses.
"""

from pydantic import BaseModel
from typing import List, Optional

class PredictionRequest(BaseModel):
    """Schéma pour les requêtes de prédiction."""
    features: List[float]
    
    class Config:
        example = {
            "features": [2000, 3, 2, 50000]
        }

class PredictionResponse(BaseModel):
    """Schéma pour les réponses de prédiction."""
    prediction: float
    confidence: Optional[float] = None
