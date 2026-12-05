from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np

def eval(y_test,prediction)-> dict:
    metrix={'Rmse':np.sqrt(mean_squared_error(y_test,prediction)),
            'Mae':mean_absolute_error(y_test,prediction),
            'R2':r2_score(y_test,prediction)}
    return metrix