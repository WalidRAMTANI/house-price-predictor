"""
Module d'évaluation des modèles de machine learning.
Fournit des métriques pour les tâches de régression et classification.
"""

from sklearn.metrics import (
    mean_squared_error, r2_score, mean_absolute_error,
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
)
import numpy as np

class ModelEvaluator:
    """Classe pour évaluer et comparer les performances des modèles."""
    
    def __init__(self, task_type='regression'):
        """
        Initialise l'evaluator.
        
        Args:
            task_type (str): 'regression' ou 'classification'
        """
        self.task_type = task_type
        self.results = {}
    
    def evaluate_regression(self, model, X_test, y_test, model_name):
        """Évalue un modèle de régression."""
        y_pred = model.predict(X_test)
        
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        self.results[model_name] = {
            'MSE': mse,
            'RMSE': rmse,
            'MAE': mae,
            'R2': r2
        }
        
        print(f"\n{model_name}")
        print(f"   RMSE: {rmse:.4f}")
        print(f"   MAE: {mae:.4f}")
        print(f"   R2: {r2:.4f}")
        
        return self.results[model_name]
    
    def evaluate_classification(self, model, X_test, y_test, model_name):
        """Évalue un modèle de classification."""
        y_pred = model.predict(X_test)
        
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        self.results[model_name] = {
            'Accuracy': accuracy,
            'Precision': precision,
            'Recall': recall,
            'F1': f1
        }
        
        print(f"\n{model_name}")
        print(f"   Accuracy: {accuracy:.4f}")
        print(f"   Precision: {precision:.4f}")
        print(f"   Recall: {recall:.4f}")
        print(f"   F1: {f1:.4f}")
        
        return self.results[model_name]
    
    def compare_models(self):
        """Affiche une comparaison de tous les modèles."""
        print("\nComparaison des modèles:")
        for model_name, metrics in self.results.items():
            print(f"\n{model_name}: {metrics}")
