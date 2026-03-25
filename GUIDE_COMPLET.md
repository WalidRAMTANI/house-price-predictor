# Guide Complet - Projet Machine Learning

## Résumé du projet

Ce projet inclut un pipeline ML complet et fonctionnel avec:

- Pipeline de préparation de données (nettoyage, normalisation, encodage)
- Entraînement de 3 modèles différents (régression linéaire, Random Forest, SVR)
- Évaluation et comparaison des performances
- API REST avec FastAPI pour les prédictions
- Interface web interactive
- Sauvegarde automatique du meilleur modèle

---

## Démarrage rapide

### 1. Activation de l'environnement virtuel
```bash
cd /Users/ramtani/Documents/important\ apps/learning/computer\ science/projet3
source venv/bin/activate
```

### 2. Générer les données d'exemple
```bash
python generate_data.py
```
Crée un dataset de 200 maisons avec 6 features + 1 target (prix)

### 3. Entraîner les modèles
```bash
python train.py
```
Entraîne:
- Linear Regression (R² = 0.9205) - MEILLEUR
- Random Forest (R² = 0.8945)
- SVR (R² = -0.0361)

Résultat: Linear Regression sauvegardé comme meilleur modèle

### 4. Lancer l'API FastAPI
```bash
python -m uvicorn api.main:app --port 8000
```
API disponible à http://localhost:8000

### 5. Tester l'API
```bash
python test_api.py
```

---

## 📁 Structure du projet

```
projet3/
├── data/
│   ├── raw/
│   │   └── houses.csv          # Dataset brut
│   └── processed/              # Données traitées
├── src/
│   ├── __init__.py
│   ├── utils.py                # Fonctions utilitaires
│   ├── data_processing.py      # Nettoyage & préparation
│   ├── model_training.py       # Entraînement des modèles
│   └── model_evaluation.py     # Évaluation des performances
├── models/
│   └── Linear_Regression.pkl   # Modèle sauvegardé
├── api/
│   ├── __init__.py
│   ├── main.py                 # Serveur FastAPI
│   └── schemas.py              # Schémas Pydantic
├── web/
│   ├── index.html              # Interface web
│   └── style.css               # Styles
├── notebooks/                  # Jupyter notebooks
├── venv/                       # Environnement virtuel
├── generate_data.py            # Générateur de dataset
├── train.py                    # Script d'entraînement
├── test_api.py                 # Tests de l'API
├── requirements.txt            # Dépendances
└── README.md                   # Documentation
```

---

## 🔧 Utilisation détaillée

### Modifier le dataset
Éditez `generate_data.py` pour:
- Changer le nombre de samples
- Ajouter/modifier des features
- Utiliser un vrai dataset (CSV, Excel, etc.)

### Changer le type de problème
Dans `train.py`, changez:
```python
TASK_TYPE = "classification"  # Au lieu de "regression"
TARGET_COLUMN = "survived"    # Au lieu de "price"
```

### Utiliser votre propre dataset
```python
# Dans train.py
DATA_PATH = "data/raw/votre_dataset.csv"
```

### Ajouter des modèles
Ajoutez dans `src/model_training.py`:
```python
from sklearn.ensemble import GradientBoostingRegressor

# Dans train_regression_models()
self.models['Gradient Boosting'] = GradientBoostingRegressor()
```

---

## Résultats actuels

Meilleur Modèle: Linear Regression
- RMSE: 56,296.83 €
- MAE: 42,061.58 €
- R²: 0.9205 (92% de variance expliquée)

Comparaison:
| Modèle | RMSE | R² | Rang |
|--------|------|-----|------|
| Linear Regression | 56,296 | 0.9205 | 1er |
| Random Forest | 64,862 | 0.8945 | 2ème |
| SVR | 203,289 | -0.0361 | 3ème |

---

## API Endpoints

### 1. Health Check
```bash
GET /health
# Response: {"status": "API est active"}
```

### 2. Obtenir les infos
```bash
GET /
# Response: {"message": "...", "endpoints": {...}}
```

### 3. Faire une prédiction
```bash
POST /predict
Content-Type: application/json

{
  "features": [2500, 3, 2, 10, 1, 0]
}

# Response:
{
  "prediction": 573456.78,
  "confidence": 0.95
}
```

Features:
- square_feet (surface en pieds carrés)
- bedrooms (nombre de chambres)
- bathrooms (nombre de salles de bain)
- age (âge de la maison en années)
- neighborhood (quartier: 0=Downtown, 1=Suburbs, 2=Rural)
- type (type: 0=House, 1=Apartment, 2=Condo)

---

## Interface Web

Accédez à: http://localhost:8000/web

Features:
- Interface simple et élégante
- Entrez les features séparées par des virgules
- Récevez une prédiction en temps réel
- Affichage du score de confiance

---

## Utilisation en Python

```python
import joblib
import numpy as np

# Charger le modèle
model = joblib.load('models/Linear_Regression.pkl')

# Prédiction
features = np.array([[2500, 3, 2, 10, 1, 0]])
prediction = model.predict(features)[0]
print(f"Prix prédit: ${prediction:,.2f}")
```

---

## 📚 Concepts clés expliqués

### Régression vs Classification
- **Régression**: Prédire une valeur continue (prix)
- **Classification**: Prédire une catégorie (oui/non)

### Train/Test Split (80/20)
- **Training (160)**: Utilisé pour entraîner
- **Testing (40)**: Utilisé pour évaluer

### Normalisation (StandardScaler)
Ramène tous les features à une échelle comparable:
```
x_normalized = (x - mean) / std_dev
```

### Métriques de régression
- **RMSE**: Erreur moyenne quadratique (racine)
- **MAE**: Erreur absolue moyenne
- **R²**: Proportion de variance expliquée (0-1)

---

## 🔗 Ressources utiles

- scikit-learn: https://scikit-learn.org/
- FastAPI: https://fastapi.tiangolo.com/
- pandas: https://pandas.pydata.org/
- NumPy: https://numpy.org/

---

## 💡 Prochaines étapes

1. **Améliorer les données**
   - Plus de samples
   - Plus de features pertinentes
   - Traiter les outliers

2. **Hyperparameter Tuning**
   - GridSearchCV
   - RandomizedSearchCV

3. **Feature Engineering**
   - Créer nouvelles features
   - Interactions entre features

4. **Cross-validation**
   - K-Fold validation
   - Évaluation plus robuste

5. **Déploiement**
   - Docker
   - Cloud (AWS, Azure, GCP)

---

## Troubleshooting

### ModuleNotFoundError
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### API ne démarre pas
```bash
# Vérifier le port 8000
lsof -i :8000
# Arrêter: kill -9 <PID>
```

### Modèle non trouvé
Exécutez d'abord: python train.py

---

Projet créé le: 24 mars 2026
