# src/evaluate.py

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluate_model(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    return mae, rmse


def evaluate_all_models(models, X_test, y_test):
    results = {}

    for name, model in models.items():
        y_pred = model.predict(X_test)
        mae, rmse = evaluate_model(y_test, y_pred)

        results[name] = {
            "MAE": mae,
            "RMSE": rmse
        }

    return results