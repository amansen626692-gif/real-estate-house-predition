import math
import os

import joblib
import pandas as pd
from django.conf import settings

# Pathof the ready-made model (no training code in this project)
MODEL_PATH = os.path.join(settings.BASE_DIR, "ml_models", "house_model.pkl")

# model column name->  our form field name
#the model column names must be exactly the same as in training data)
FEATURES = {
    "carpet_area_sqft": "area",
    "floor_num":"floor",
    "bathroom": "bathrooms",
    "balcony": "balcony",
    "location_grouped": "location",
    "Furnishing":"furnishing",
    "Transaction": "transaction",
    "Ownership": "ownership",
    
    "facing":"facing",
}

_model = None  #the model isloaded only once


def predict_price(data):
    """data = dict from the form, example: {"area": 900, "floor": 3, ...}"""
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)

    #The model needs a table with column names, not a plain list
    row = {column: [data[field]] for column, field in FEATURES.items()}
    prediction = _model.predict(pd.DataFrame(row))[0]


#If model predicts the real price, change this line to: return float(prediction)
    return math.exp(float(prediction))
