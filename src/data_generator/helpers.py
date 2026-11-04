import numpy as np
import pandas as pd
from src.data_generator.config import SIMULATION_END, DAY_OF_WEEK_WEIGHTS

def constrain_to_valid_window(timestamps, sender_ids, receiver_ids, accounts_df, rng):
    """Resamples timestamps that come before or after sender/receiver account creation."""

    ts_array = pd.DatetimeIndex(timestamps).values.copy()

    creation_map = accounts_df.set_index('account_id')['creation_date'].to_dict()
    sender_creation = pd.to_datetime([creation_map[s] for s in sender_ids]).values
    receiver_creation = pd.to_datetime([creation_map[r] for r in receiver_ids]).values
    min_valid = pd.DatetimeIndex(np.maximum(sender_creation, receiver_creation))

    invalid_mask = ts_array < min_valid.values
    if invalid_mask.sum() == 0:
        return timestamps
    sim_end = pd.Timestamp(SIMULATION_END)

    for idx in np.where(invalid_mask)[0]:
        min_date = min_valid[idx].normalize()
        valid_dates = pd.date_range(min_date, sim_end, freq='D')
        if len(valid_dates) == 0:
            continue

        dow = valid_dates.dayofweek
        dow_weights = pd.Series(dow).map(DAY_OF_WEEK_WEIGHTS).values

        is_15 = valid_dates.day == 15
        next_day = valid_dates + pd.Timedelta(days=1)
        is_last = next_day.month != valid_dates.month
        is_spike = is_15 | is_last
        dom_mult = np.where(is_spike, 2, 1)

        probs = dow_weights * dom_mult
        probs = probs / probs.sum()

        new_date = rng.choice(valid_dates, p=probs)

        orig_ts = pd.Timestamp(ts_array[idx])

        new_timestamp = pd.Timestamp(new_date) + pd.Timedelta(hours =orig_ts.hour, minutes=orig_ts.minute, seconds=orig_ts.second)
        ts_array[idx] = np.datetime64(new_timestamp)
    return pd.DatetimeIndex(ts_array)

