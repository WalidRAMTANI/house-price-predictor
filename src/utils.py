"""
Utilitaires pour le chargement et la manipulation des données.
Fournit des fonctions de base pour charger, sauvegarder et analyser les données.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

def load_data(filepath):
    """Charge les données depuis un fichier CSV."""
    return pd.read_csv(filepath)

def save_data(df, filepath):
    """Sauvegarde les données dans un fichier CSV."""
    df.to_csv(filepath, index=False)

def basic_stats(df):
    """Affiche les statistiques descriptives du DataFrame."""
    print(df.describe())
    print(f"\nDimensions: {df.shape}")
    print(f"\nValeurs manquantes:\n{df.isnull().sum()}")
