import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib
import os

CATEGORICAL = ['crop_type', 'soil_type', 'season']
NUMERIC = ['rainfall_mm', 'temperature_c', 'humidity_pct',
           'nitrogen', 'phosphorus', 'potassium', 'area_hectares']
TARGET = 'yield_tons_per_hectare'


def fit_and_save(df, model_dir='model'):
    os.makedirs(model_dir, exist_ok=True)
    encoders = {}
    for col in CATEGORICAL:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le
    scaler = StandardScaler()
    df[NUMERIC] = scaler.fit_transform(df[NUMERIC])
    joblib.dump(encoders, f'{model_dir}/encoders.pkl')
    joblib.dump(scaler, f'{model_dir}/scaler.pkl')
    return df, encoders, scaler


def transform(data: dict, model_dir='model'):
    encoders = joblib.load(f'{model_dir}/encoders.pkl')
    scaler = joblib.load(f'{model_dir}/scaler.pkl')
    df = pd.DataFrame([data])
    for col in CATEGORICAL:
        df[col] = encoders[col].transform(df[col].astype(str))
    df[NUMERIC] = scaler.transform(df[NUMERIC])
    return df[CATEGORICAL + NUMERIC]
