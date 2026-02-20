# ML Flask API

Production-style Flask API to serve ML model predictions.

## Run

pip install -r requirements.txt
python run.py

## Endpoint

POST /predict

{
  "features": [5.1, 3.5, 1.4, 0.2]
}