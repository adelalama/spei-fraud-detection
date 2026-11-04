from datetime import date

DEFAULT_SEED = 42
DEFAULT_N_ACCOUNTS = 60_000
SIMULATION_START = date(2026, 1, 1)
SIMULATION_END = date(2026, 6, 30)

DAY_OF_WEEK_WEIGHTS = {
    0: 5,
    1: 5,
    2: 5,
    3: 5,
    4: 5,
    5: 3,
    6: 2,
}

HOUR_WEIGHTS = {
    0: 0.5,
    1: 0.3,
    2: 0.2,
    3: 0.2,
    4: 0.3,
    5: 0.7,
    6: 1.5,
    7: 3.0,
    8: 6.0,
    9: 8.0,
    10: 9.0,
    11: 8.0,
    12: 5.0,
    13: 4.5,
    14: 7.0,
    15: 8.0,
    16: 7.5,
    17: 6.5,
    18: 5.0,
    19: 4.5,
    20: 4.0,
    21: 3.0,
    22: 2.0,
    23: 1.0,
}
