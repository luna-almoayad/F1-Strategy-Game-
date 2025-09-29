
DEFAULT_FUEL_CAPACITY = 110.0
FUEL_BURN_KG_PER_LAP = 1.6
BASE_LAP_TIME = 80.0
FUEL_WEIGHT_PENALTY = 0.035
WEAR_PENALTY = 0.45
PIT_LOSS_TIME = 22.0
SAFETY_CAR_PROB_PER_LAP = 0.025

PACE_MODIFIERS = {
    'conservative': {'lap_delta': +1.2, 'wear_mult': 0.75, 'fail_mult': 0.7},
    'normal':       {'lap_delta': 0.0,  'wear_mult': 1.0,  'fail_mult': 1.0},
    'aggressive':   {'lap_delta': -0.7, 'wear_mult': 1.35, 'fail_mult': 1.4},
}
