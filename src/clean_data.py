import pandas as pd

def clean_data(df):
    df_copy = df.copy()
    df_copy['missing_flag'] = df_copy[['pH', 'turbidity']].isna().any(axis=1)
    df_copy = df_copy.fillna(0)
    df_copy['pH'] = df_copy['pH'].clip(lower=0, upper=14)
    df_copy['turbidity'] = df_copy['turbidity'].clip(lower=0)
    return df_copy