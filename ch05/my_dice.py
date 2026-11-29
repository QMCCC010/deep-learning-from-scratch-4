import numpy as np

def roll_dice(default_n = 2):
    x = 0
    for _ in range(default_n):
        x += np.random.choice([1, 2, 3, 4, 5, 6])
    return x

trial = 1000
n = 0
V = 0

for _ in range(trial):
    s = roll_dice()
    n += 1
    V += (s - V) / n
    print(V)