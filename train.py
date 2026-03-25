"""
Script principal pour entraîner le pipeline de machine learning.
Charge les données, entraîne les modèles et sauvegarde le meilleur.
"""

import pandas as pd
from src.data_processing import DataProcessor
from src.model_training import ModelTrainer
from src.model_evaluation import ModelEvaluator

# Configuration
DATA_PATH = "data/raw/houses.csv"
TARGET_COLUMN = "price"
CATEGORICAL_COLS = ["neighborhood", "type"]
TASK_TYPE = "regression"

def main():
    print("=" * 50)
    print("MACHINE LEARNING PIPELINE")
    print("=" * 50)
    
    # Etape 1: Chargement des données
    print("\n1. Chargement des données...")
    df = pd.read_csv(DATA_PATH)
    print(f"Dataset shape: {df.shape}")
    print(df.head())
    
    # Etape 2: Préparation des données
    print("\n2. Préparation des données...")
    processor = DataProcessor()
    X_train, X_test, y_train, y_test = processor.prepare_data(
        df, TARGET_COLUMN, CATEGORICAL_COLS
    )
    print(f"X_train: {X_train.shape}, X_test: {X_test.shape}")
    
    # Etape 3: Entraînement des modèles
    print("\n3. Entraînement des modèles...")
    trainer = ModelTrainer(task_type=TASK_TYPE)
    
    if TASK_TYPE == "regression":
        trainer.train_regression_models(X_train, y_train)
    else:
        trainer.train_classification_models(X_train, y_train)
    
    # Etape 4: Évaluation des modèles
    print("\n4. Évaluation des modèles...")
    evaluator = ModelEvaluator(task_type=TASK_TYPE)
    
    best_score = -float('inf')
    best_model_name = None
    
    for model_name, model in trainer.models.items():
        if TASK_TYPE == "regression":
            scores = evaluator.evaluate_regression(model, X_test, y_test, model_name)
            score = scores['R2']
        else:
            scores = evaluator.evaluate_classification(model, X_test, y_test, model_name)
            score = scores['Accuracy']
        
        if score > best_score:
            best_score = score
            best_model_name = model_name
            trainer.best_model = model
            trainer.best_model_name = model_name
    
    # Etape 5: Sauvegarde du meilleur modèle
    print("\n5. Sauvegarde du meilleur modèle...")
    trainer.save_model(trainer.best_model, f"models/{best_model_name.replace(' ', '_')}.pkl")
    print(f"Meilleur modèle: {best_model_name}")
    
    # Etape 6: Résumé
    evaluator.compare_models()
    print("\n" + "=" * 50)
    print("Pipeline terminé avec succès!")
    print("=" * 50)

if __name__ == "__main__":
    main()
