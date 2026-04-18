import time
import numpy as np
import optuna
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.svm import SVC, SVR
from xgboost import XGBClassifier, XGBRegressor
from lightgbm import LGBMClassifier, LGBMRegressor
from sklearn.model_selection import cross_val_score
from sklearn.inspection import permutation_importance

optuna.logging.set_verbosity(optuna.logging.WARNING)

CLASSIFICATION_MODELS = {
    "Logistic Regression": (LogisticRegression, {
        "C": ("float", 0.01, 10.0),
        "max_iter": ("int", 100, 1000),
    }),
    "Random Forest": (RandomForestClassifier, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 20),
        "min_samples_split": ("int", 2, 20),
    }),
    "XGBoost": (XGBClassifier, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 12),
        "learning_rate": ("float", 0.01, 0.3),
        "subsample": ("float", 0.6, 1.0),
    }),
    "LightGBM": (LGBMClassifier, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 12),
        "learning_rate": ("float", 0.01, 0.3),
        "num_leaves": ("int", 20, 100),
    }),
    "KNN": (KNeighborsClassifier, {
        "n_neighbors": ("int", 3, 25),
        "weights": ("categorical", ["uniform", "distance"]),
    }),
    "SVM": (SVC, {
        "C": ("float", 0.1, 10.0),
        "kernel": ("categorical", ["rbf", "linear"]),
    }),
}

REGRESSION_MODELS = {
    "Linear Regression": (LinearRegression, {}),
    "Random Forest": (RandomForestRegressor, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 20),
        "min_samples_split": ("int", 2, 20),
    }),
    "XGBoost": (XGBRegressor, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 12),
        "learning_rate": ("float", 0.01, 0.3),
        "subsample": ("float", 0.6, 1.0),
    }),
    "LightGBM": (LGBMRegressor, {
        "n_estimators": ("int", 50, 300),
        "max_depth": ("int", 3, 12),
        "learning_rate": ("float", 0.01, 0.3),
        "num_leaves": ("int", 20, 100),
    }),
    "KNN": (KNeighborsRegressor, {
        "n_neighbors": ("int", 3, 25),
        "weights": ("categorical", ["uniform", "distance"]),
    }),
    "SVR": (SVR, {
        "C": ("float", 0.1, 10.0),
        "kernel": ("categorical", ["rbf", "linear"]),
    }),
}


def _sample_params(trial, param_space):
    params = {}
    for name, spec in param_space.items():
        if spec[0] == "int":
            params[name] = trial.suggest_int(name, spec[1], spec[2])
        elif spec[0] == "float":
            params[name] = trial.suggest_float(name, spec[1], spec[2], log=True)
        elif spec[0] == "categorical":
            params[name] = trial.suggest_categorical(name, spec[1])
    return params


def train_single_model(algorithm_name, X_train, y_train, X_test, y_test, task_type, feature_names, n_trials=20):
    models = CLASSIFICATION_MODELS if task_type == "classification" else REGRESSION_MODELS
    model_cls, param_space = models[algorithm_name]

    scoring = "f1_weighted" if task_type == "classification" else "r2"

    start_time = time.time()

    if not param_space:
        best_params = {}
    else:
        def objective(trial):
            params = _sample_params(trial, param_space)
            extra = {}
            if "XGB" in algorithm_name:
                extra["verbosity"] = 0
                extra["use_label_encoder"] = False
            if "LightGBM" in algorithm_name:
                extra["verbose"] = -1
            if "SVM" in algorithm_name or "SVR" in algorithm_name:
                extra["probability"] = True if task_type == "classification" else False

            model = model_cls(**params, **extra)
            score = cross_val_score(model, X_train, y_train, cv=3, scoring=scoring, n_jobs=-1)
            return score.mean()

        study = optuna.create_study(direction="maximize")
        study.optimize(objective, n_trials=n_trials, show_progress_bar=False)
        best_params = study.best_params

    extra = {}
    if "XGB" in algorithm_name:
        extra["verbosity"] = 0
        extra["use_label_encoder"] = False
    if "LightGBM" in algorithm_name:
        extra["verbose"] = -1
    if algorithm_name == "SVM" and task_type == "classification":
        extra["probability"] = True

    model = model_cls(**best_params, **extra)
    model.fit(X_train, y_train)

    training_time = round(time.time() - start_time, 2)

    y_pred = model.predict(X_test)
    y_proba = None
    if task_type == "classification" and hasattr(model, "predict_proba"):
        try:
            y_proba = model.predict_proba(X_test)
        except Exception:
            pass

    importance = _get_feature_importance(model, X_test, y_test, feature_names, scoring)

    return {
        "model": model,
        "best_params": best_params,
        "y_pred": y_pred,
        "y_proba": y_proba,
        "training_time": training_time,
        "feature_importance": importance,
    }


def _get_feature_importance(model, X_test, y_test, feature_names, scoring):
    if hasattr(model, "feature_importances_"):
        imp = model.feature_importances_
        indices = np.argsort(imp)[::-1][:15]
        return {feature_names[i]: round(float(imp[i]), 4) for i in indices}

    if hasattr(model, "coef_"):
        coef = np.abs(model.coef_).flatten() if model.coef_.ndim > 1 else np.abs(model.coef_)
        if len(coef) == len(feature_names):
            indices = np.argsort(coef)[::-1][:15]
            return {feature_names[i]: round(float(coef[i]), 4) for i in indices}

    try:
        result = permutation_importance(model, X_test, y_test, n_repeats=5, random_state=42, scoring=scoring, n_jobs=-1)
        imp = result.importances_mean
        indices = np.argsort(imp)[::-1][:15]
        return {feature_names[i]: round(float(imp[i]), 4) for i in indices}
    except Exception:
        return {}
