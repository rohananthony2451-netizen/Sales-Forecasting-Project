

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor


def train_models(X_train, y_train):
    models = {}

    lr = LinearRegression()
    lr.fit(X_train, y_train)
    models['Linear Regression'] = lr

    rf = RandomForestRegressor(n_estimators=100, n_jobs=-1, random_state=42)
    rf.fit(X_train, y_train)
    models['Random Forest'] = rf

    xgb = XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    xgb.fit(X_train, y_train)
    models['XGBoost'] = xgb

    return models