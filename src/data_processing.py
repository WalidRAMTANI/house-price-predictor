"""
Module de préparation des données pour le machine learning.
Inclut le nettoyage, la normalisation et l'encodage des données.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split

class DataProcessor:
    """
    Classe responsable du traitement complet des données.
    Gère le nettoyage, l'encodage, la normalisation et le split train/test.
    """
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
    
    def handle_missing_values(self, df, strategy='mean'):
        """Traite les valeurs manquantes."""
        if strategy == 'mean':
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
        elif strategy == 'drop':
            df = df.dropna()
        return df
    
    def encode_categorical(self, df, categorical_cols, fit=True):
        """Encode les colonnes catégories avec LabelEncoder."""
        df_copy = df.copy()
        for col in categorical_cols:
            if fit:
                self.label_encoders[col] = LabelEncoder()
                df_copy[col] = self.label_encoders[col].fit_transform(df_copy[col])
            else:
                df_copy[col] = self.label_encoders[col].transform(df_copy[col])
        return df_copy
    
    def scale_features(self, X, fit=True):
        """Normalise les features avec StandardScaler."""
        if fit:
            return self.scaler.fit_transform(X)
        return self.scaler.transform(X)
    
    def remove_outliers(self, df, column, threshold=3):
        """Supprime les outliers basé sur le z-score."""
        z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
        return df[z_scores < threshold]
    
    def prepare_data(self, df, target_col, categorical_cols=None, test_size=0.2):
        """
        Pipeline complet de préparation des données.
        - Nettoyage des valeurs manquantes
        - Encodage des variables catégories
        - Séparation des features et du target
        - Split train/test
        - Normalisation des données
        """
        # Nettoyage
        df = self.handle_missing_values(df)
        
        # Encodage des catégories
        if categorical_cols:
            df = self.encode_categorical(df, categorical_cols)
        
        # Séparation features et target
        X = df.drop(columns=[target_col])
        y = df[target_col]
        
        # Split train/test
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        # Normalisation
        X_train_scaled = self.scale_features(X_train, fit=True)
        X_test_scaled = self.scale_features(X_test, fit=False)
        
        return X_train_scaled, X_test_scaled, y_train, y_test
