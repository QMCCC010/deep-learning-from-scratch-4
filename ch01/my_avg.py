import numpy as np

np.random.seed(42)
"""
直接法
"""
# rewards = []

# for n in range(1, 11):
#     reward = np.random.rand()
#     rewards.append(reward)
#     Q = sum(rewards) / n
# print(Q)
"""
增量式方法: Q = (1 - 1 / n) * Q + 1/n * R = Q + 1/n * (R - Q)
"""
Q = 0
for n in range(1, 11):
    reward = np.random.rand()
    Q = Q + 1/n * (reward - Q)
    print(Q)