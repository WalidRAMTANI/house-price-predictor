"""
Script de génération d'un dataset d'exemple.
Crée un dataset synthétique de prix de maisons pour les tests et démonstrations.
"""

import pandas as pd
import numpy as np

# Paramètres de génération
np.random.seed(42)
n_samples = 200

# Création du dataset
data = {
    'square_feet': np.random.uniform(1000, 5000, n_samples),
    'bedrooms': np.random.randint(1, 6, n_samples),
    'bathrooms': np.random.randint(1, 4, n_samples),
    'age': np.random.randint(1, 50, n_samples),
    'neighborhood': np.random.choice(['Downtown', 'Suburbs', 'Rural'], n_samples),
    'type': np.random.choice(['House', 'Apartment', 'Condo'], n_samples),
}

df = pd.DataFrame(data)

# Création de la colonne target (prix) basée sur les features
df['price'] = (
    df['square_feet'] * 150 +
    df['bedrooms'] * 50000 +
    df['bathrooms'] * 30000 -
    df['age'] * 1000 +
    np.random.normal(0, 50000, n_samples)
)

# Sauvegarde
df.to_csv('data/raw/houses.csv', index=False)
print("Dataset créé: data/raw/houses.csv")
print(df.head(10))
