"""
Script de test pour l'API Machine Learning.
Teste les endpoints disponibles.
"""

import requests
import json
import time

API_URL = "http://localhost:8000"

def test_api():
    print("Test de l'API Machine Learning")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Vérification que l'API est active...")
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Erreur: {e}")
        return
    
    # Test 2: Root endpoint
    print("\n2. Informations sur l'API...")
    try:
        response = requests.get(f"{API_URL}/")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Erreur: {e}")
    
    # Test 3: Prédiction
    print("\n3. Faire une prédiction...")
    try:
        data = {
            "features": [2500, 3, 2, 10, 1, 0]
        }
        response = requests.post(
            f"{API_URL}/predict",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Prédiction réussie!")
            print(f"   Valeur prédite: ${result['prediction']:,.2f}")
            print(f"   Confiance: {result['confidence']*100:.1f}%")
        else:
            print(f"Erreur: {response.text}")
    except Exception as e:
        print(f"Erreur: {e}")
    
    print("\n" + "=" * 50)
    print("Tests terminés!")

if __name__ == "__main__":
    time.sleep(2)  # Attendre que l'API soit prête
    test_api()
