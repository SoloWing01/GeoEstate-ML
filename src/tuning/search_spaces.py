def rf_search_space(trial):

    return {
        'n_estimators': trial.suggest_int(
            'n_estimators', 100, 500, step=50
        ),

        'max_depth': trial.suggest_int(
            'max_depth', 5, 30
        ),

        'max_features': trial.suggest_float(
            'max_features', 0.4, 1.0
        )
    }