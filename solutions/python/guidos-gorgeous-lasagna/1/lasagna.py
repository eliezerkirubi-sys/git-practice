EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    "For calculating the bake time remaining"
    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):

    "Parameters include the number of layers * the preparation time"
    return number_of_layers * PREPARATION_TIME

def elapsed_time_in_minutes(number_of_layers,elapsed_bake_time):
    "Calculates the total time spent cooking"
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    