from sklearn.metrics import mean_squared_error
import numpy as np

def objective(
    trial,
    model_class,
    search_space,
    X_train,
    y_train,
    X_eval,
    y_eval
):

    params = search_space(trial)

    model = model_class(**params)

    model.fit(X_train, y_train)

    prediction = model.predict(X_eval)

    rmse = np.sqrt(
        mean_squared_error(y_eval, prediction)
    )

    return rmse