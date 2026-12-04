from sklearn.pipeline import Pipeline

def create_pipeline(preprcessing,model,model_suffix):
    pl=Pipeline([('preprocessing',preprcessing),
                 f'{model_suffix}',model])
    return pl