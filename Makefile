.PHONY: help install venv data train api test clean

help:
	@echo "🤖 Projet Machine Learning - Commandes utiles"
	@echo "=============================================="
	@echo ""
	@echo "make install     - Install dependencies"
	@echo "make venv        - Create virtual environment"
	@echo "make data        - Generate example dataset"
	@echo "make train       - Train models"
	@echo "make api         - Start FastAPI server"
	@echo "make test        - Test the API"
	@echo "make clean       - Remove cache and temporary files"
	@echo "make notebook    - Open Jupyter notebook"

venv:
	python3 -m venv venv
	source venv/bin/activate && pip install --upgrade pip

install: venv
	source venv/bin/activate && pip install -r requirements.txt

data:
	source venv/bin/activate && python generate_data.py

train:
	source venv/bin/activate && python train.py

api:
	source venv/bin/activate && python -m uvicorn api.main:app --reload --port 8000

test:
	source venv/bin/activate && python test_api.py

notebook:
	source venv/bin/activate && jupyter notebook notebooks/
