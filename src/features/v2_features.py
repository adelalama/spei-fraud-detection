import numpy as np
import pandas as pd
from src.features.load_data import load_fct_features, load_dim_accounts

def add_v2_features(df):
    #receiver_age_days
    dim = load_dim_accounts()

    creation_date_map = dim.set_index('account_id')['creation_date'].to_dict()
    df['receiver_creation_date'] = df['receiver_account_id'].map(creation_date_map)
    df['receiver_age_days'] = (df['transaction_date'] - df['receiver_creation_date']).dt.days

    #amount_zscore
    df = df.sort_values(['sender_account_id', 'transaction_date']).reset_index(drop=True)

    df['amount'] = df['amount'].astype(float)
    df['sender_amt_mean_prior'] = df.groupby('sender_account_id')['amount'].transform(
        lambda x: x.shift(1).expanding().mean()
    )
    df['sender_amt_std_prior'] = df.groupby('sender_account_id')['amount'].transform(
        lambda x: x.shift(1).expanding().std()
    )
    df['sender_amount_zscore'] = (
            (df['amount'] - df['sender_amt_mean_prior']) / df['sender_amt_std_prior']
    )
    df['sender_amount_zscore'] = df['sender_amount_zscore'].fillna(0).replace([np.inf, -np.inf], 0)
    df['sender_amount_zscore'] = df['sender_amount_zscore'].clip(-10, 10)

    def amount_cv(group):
        rolled = group.rolling('7d', on= 'transaction_date', closed = 'left')['amount']
        return rolled.std() / rolled.mean()

    df['sender_amount_cv_7d'] = df.groupby('sender_account_id', group_keys=False).apply(amount_cv)
    df['sender_amount_cv_7d'] = df['sender_amount_cv_7d'].fillna(0).replace([np.inf, -np.inf], 0)


    df = df.drop(columns=['receiver_creation_date', 'sender_amt_mean_prior', 'sender_amt_std_prior'])

    return df

