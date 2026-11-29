import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

"""
多臂老虎机类
"""
class Bandit:
    def __init__(self, arms=10):
        self.rates = np.random.rand(arms)

    def play(self, arm):
        rate = self.rates[arm]
        if rate > np.random.rand():
            return 1
        else:
            return 0


"""
智能体类，实现ε-greedy算法
"""
class Agent:
    def __init__(self, epsilon=0.1, action_size=10):
        self.epsilon = epsilon
        self.Qs = np.zeros(action_size)
        self.ns = np.zeros(action_size)

    def update(self, action, reward):
        self.ns[action] += 1
        self.Qs[action] += (reward - self.Qs[action]) / self.ns[action]

    def get_action(self):
        action = np.argmax(self.Qs) if np.random.rand() > self.epsilon else np.random.randint(0, len(self.Qs))
        return action

runs = 200
steps = 1000
epsilon = 0.1
all_rates = np.zeros((runs, steps))

for run in range(runs):
    bandit = Bandit()
    agent = Agent(epsilon=epsilon)
    total_reward = 0
    rates = [] # 胜率

    for step in range(steps):
        action = agent.get_action()
        reward = bandit.play(action)
        agent.update(action, reward)
        total_reward += reward

        rates.append(total_reward / (step + 1))
    all_rates[run] = rates

avg_rates = np.average(all_rates, axis=0)

# 图形绘制 1
plt.ylabel('Rates')
plt.xlabel('Steps')
plt.plot(avg_rates)
plt.show()
