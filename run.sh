#!/bin/bash
# Instalar dependencias (entorno virtual recomendado)
# python3 -m venv venv
# source venv/bin/activate
# pip install flask pandas openpyxl
export FLASK_APP=app.py
flask run --host=0.0.0.0 --port=5000