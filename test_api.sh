#!/bin/bash

echo "🧪 Test de l'API ML"
echo "===================="

# Test 1: Health check
echo -e "\n1️⃣ Vérification que l'API est active..."
curl http://localhost:8000/health

# Test 2: Prédiction
echo -e "\n\n2️⃣ Faire une prédiction..."
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "features": [2500, 3, 2, 10, 1, 0]
  }'

echo -e "\n\n✅ Tests terminés!"
