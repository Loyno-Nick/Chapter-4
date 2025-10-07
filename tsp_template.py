import random

MAX_TRIALS = 100

tsp = [[0, 400, 500, 300],
       [400, 0, 300, 500],
       [500, 300, 0, 400],
       [300, 500, 400, 0]
       ]
cities = len(tsp)

def Value(state):
    n = len(state)
    count_attacks = 0
    for i in range(n):
        for j in range(i+1, n):
            if state[i] == state[j]: count_attacks += 1
            if abs(state[i] - state[j]) == abs(i - j):
                count_attacks += 1

    return count_attacks
    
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
    trial = 0
    while trial < MAX_TRIALS:
        new_state = get_neighbor(state)
        if Value(new_state) <= Value(state):
            state = new_state
            trial = 0
        else:
            trial += 1
    return state


best_state = []
best_dist = 100000
for k in range(20):
    state = list(range(cities))
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    if best_dist > v:
        best_dist = v
        best_state = state
    
print(best_state, best_dist)
