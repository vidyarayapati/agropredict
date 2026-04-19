import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import numpy as np
import joblib
from preprocess import fit_and_save, CATEGORICAL, NUMERIC, TARGET

df = pd.read_csv('data/crop_yield_dataset.csv')
df, encoders, scaler = fit_and_save(df.copy())

X = df[CATEGORICAL + NUMERIC]
y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(
    n_estimators=200, max_depth=12,
    min_samples_split=5, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(f"R2:   {r2_score(y_test, y_pred):.4f}")
print(f"MAE:  {mean_absolute_error(y_test, y_pred):.4f}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, y_pred)):.4f}")

cv = cross_val_score(model, X, y, cv=5, scoring='r2')
print(f"CV R2: {cv.mean():.4f} ± {cv.std():.4f}")

joblib.dump(model, 'model/yield_model.pkl')
print("Model saved to model/yield_model.pkl")
