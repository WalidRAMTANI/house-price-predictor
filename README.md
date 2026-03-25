# Projet Machine Learning - Prédiction des Prix de Maisons

Pipeline complet de Machine Learning avec scikit-learn, FastAPI et interface web interactive.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

### 1. Entraîner le modèle
```bash
python train.py
```

### 2. Lancer l'API
```bash
python -m uvicorn api.main:app --reload
```

### 3. Accéder à l'interface web
Ouvrez: http://localhost:8000/web

## Structure du projet

- `data/` - Données brutes et traitées
- `src/` - Code source (traitement, modèles, évaluation)
- `models/` - Modèles sauvegardés
- `api/` - API FastAPI
- `web/` - Interface web HTML/CSS

## Fonctionnalités

- Nettoyage et préparation des données
- Entraînement de plusieurs modèles
- Évaluation et comparaison des performances
- API REST avec FastAPI
- Interface web interactive pour les prédictions
