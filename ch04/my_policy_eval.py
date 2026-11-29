if '__file__' in globals():
    import os, sys
    sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from collections import defaultdict
from common.my_gridworld import MyGridWorld

# 进行一步迭代
def eval_onestep(pi, V, env, gamma=0.9):
    # 访问各个状态
    for state in env.states():
        if state == env.goal_state:
            V[state] = 0 # 终点的价值函数始终为0
            continue

        action_probs = pi[state] # 该状态下的动作概率
        new_V = 0

        for action, action_prob in action_probs.items():
            next_state = env.next_state(state, action)
            reward = env.reward(state, action, next_state)
            new_V += action_prob * (reward + gamma * V[next_state])
        V[state] = new_V

    return V


def policy_eval(pi, V, env, gamma, threshold=0.001):
    while True:
        old_V = V.copy()
        V = eval_onestep(pi, V, env, gamma)

        # 求更新量的最大值
        delta = 0
        for state in V.keys():
            delta = max(delta, abs(old_V[state] - V[state]))

        if delta < threshold:
            break
    return V

if __name__ == '__main__':

    env = MyGridWorld()
    V = defaultdict(lambda: 0)
    pi = defaultdict(lambda: {0: 0.25, 1: 0.25, 2: 0.25, 3: 0.25})
    gamma = 0.9

    V = policy_eval(pi, V, env, gamma)
    env.render_v(V, pi)