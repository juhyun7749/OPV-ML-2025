import numpy as np
import pandas as pd
import sklearn.metrics as metrics
import sklearn.model_selection as model_selection
import sklearn.preprocessing as preprocessing
import xgboost


def train_model(ml_dataset_csv):
    data = pd.read_csv(ml_dataset_csv)

    train_data, test_data = model_selection.train_test_split(
        data, test_size=0.2, random_state=42
    )
    x_train = train_data.select_dtypes(include=["number"]).drop(["PCE"], axis=1)
    y_train = train_data["PCE"]
    x_test = test_data.select_dtypes(include=["number"]).drop(["PCE"], axis=1)
    y_true = test_data["PCE"]

    scaler = preprocessing.StandardScaler()
    x_train_scaled = pd.DataFrame(
        scaler.fit_transform(x_train), index=x_train.index, columns=x_train.columns
    )
    x_test_scaled = scaler.transform(x_test)

    param_grid = {
        "max_depth": [3, 4, 5, 6],
        "n_estimators": [500, 600, 700],
        "learning_rate": [0.01, 0.015],
    }

    search = model_selection.GridSearchCV(
        xgboost.XGBRegressor(eval_metric="rmsle"),
        param_grid,
        cv=5,
        n_jobs=-1,
    )
    search.fit(x_train_scaled, y_train)

    regressor = xgboost.XGBRegressor(
        **search.best_params_, eval_metric="rmsle"
    )
    regressor.fit(x_train_scaled, y_train)
    cross_val_scores = model_selection.cross_val_score(
        regressor, x_train_scaled, y_train, cv=5, scoring="r2"
    )

    print(f"Cross-validation R-squared scores: {cross_val_scores}")
    print(f"Mean R-squared: {np.mean(cross_val_scores):.5f}")
    print(f"Standard deviation: {np.std(cross_val_scores):.5f}")

    train_predictions = regressor.predict(x_train_scaled)
    predictions = regressor.predict(x_test_scaled)

    train_r2 = metrics.r2_score(y_train, train_predictions)
    train_mae = metrics.mean_absolute_error(y_train, train_predictions)
    train_rmse = np.sqrt(metrics.mean_squared_error(y_train, train_predictions))
    test_r2 = metrics.r2_score(y_true, predictions)
    test_mae = metrics.mean_absolute_error(y_true, predictions)
    test_rmse = np.sqrt(metrics.mean_squared_error(y_true, predictions))

    print(f"Training R-squared: {train_r2:.5f}")
    print(f"Training Mean Absolute Error: {train_mae:.5f},RMSE: {train_rmse:.5f}")
    print(f"Test R-squared: {test_r2:.5f}")
    print(f"Test Mean Absolute Error: {test_mae:.5f}, RMSE: {test_rmse:.5f}")

    return {
        "best_params": search.best_params_,
        "train_r2": train_r2,
        "test_r2": test_r2,
    }
