import random
from math import exp

MAX_TRIALS = 100
MAX_SIDEWAYS = 100

Objects = {'A': (10, 2), 'B': (6, 3), 'C': (4, 8),
           'D': (8, 5), 'E': (9, 5), 'F': (7, 6)}
C = 15
Items = list(Objects.keys())
nObjects = len(Objects)

def Value(state):
    # write your code here
    # Hint: you will need to use Items list to access the
    #       Objects weights and values
    total_value = 0
    total_weight = 0
    for i in range(len(state)):
        if state[i] == 1:
            item = Items[i]
            value, weight = Objects[item]
            total_value += value
            total_weight += weight
    if total_weight > C:
        return 0
    return total_value

def get_neighbor(state):
    n = len(state)
    k = random.randint(0, n-1)
    j = state[k]
    while (j == state[k]):
        j = random.randint(0, n-1)
    new_state = state.copy()
    new_state[k] = j
    return new_state

def hill_climbing(state):
    trials = 0
    while trials < MAX_TRIALS:
        current_value = Value(state)
        neighbor = get_neighbor(state)
        neighbor_value = Value(neighbor)
        if neighbor_value > current_value:
            state = neighbor
            trials = 0
        else:
            trials += 1
    return state
    
bestValue = -1
bestState = []
for k in range(40):
    state = [random.randrange(2) for k in range(nObjects)]
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    
    if bestValue < v:
        bestValue = v
        bestState = state
print('best state found: ', bestState, bestValue)
    
