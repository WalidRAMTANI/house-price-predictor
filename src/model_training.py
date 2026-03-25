"""
Module d'entraînement des modèles de machine learning.
Supporte les modèles de régression et classification.
"""

from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.svm import SVR, SVC
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
import joblib

class ModelTrainer:
    """
    Classe pour entraîner et gérer les modèles ML.
    Supporte les tâches de régression et classification.
    """
    
    def __init__(self, task_type='regression'):
        """
        Initialise le trainer.
        
        Args:
            task_type (str): 'regression' ou 'classification'
        """
        self.task_type = task_type
        self.models = {}
        self.best_model = None
        self.best_model_name = None
    
    def train_regression_models(self, X_train, y_train):
        """Entraîne plusieurs modèles de régression."""
        print("Entraînement des modèles de régression...")
        
        self.models['Linear Regression'] = LinearRegression()
        self.models['Random Forest'] = RandomForestRegressor(n_estimators=100, random_state=42)
        self.models['SVR'] = SVR(kernel='rbf')
        
        for name, model in self.models.items():
            model.fit(X_train, y_train)
            print(f"  {name} - entraîné")
    
    def train_classification_models(self, X_train, y_train):
        """Entraîne plusieurs modèles de classification."""
        print("Entraînement des modèles de classification...")
        
        self.models['Logistic Regression'] = LogisticRegression(max_iter=1000, random_state=42)
        self.models['Random Forest'] = RandomForestClassifier(n_estimators=100, random_state=42)
        self.models['SVC'] = SVC(kernel='rbf', random_state=42)
        
        for name, model in self.models.items():
            model.fit(X_train, y_train)
            print(f"  {name} - entraîné")
    
    def get_best_model(self):
        """Retourne le meilleur modèle et son nom."""
        return self.best_model, self.best_model_name
    
    def save_model(self, model, filepath):
        """Sauvegarde le modèle dans un fichier."""
        joblib.dump(model, filepath)
        print(f"Modèle sauvegardé: {filepath}")
    
    def load_model(self, filepath):
        """Charge un modèle depuis un fichier."""
        return joblib.load(filepath)
