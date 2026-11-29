V = {'L1':0.0, 'L2':0.0}
count = 0

"""
覆盖法迭代求解
"""
while True:
    temp = 0.5 * (-1 + 0.9 * V['L1']) + 0.5 * (1 + 0.9 * V['L2'])
    delta = abs(temp - V['L1'])
    V['L1'] = temp

    temp = 0.5 * (0 + 0.9 * V['L1']) + 0.5 * (-1 + 0.9 * V['L2'])
    delta = max(delta, abs(temp - V['L2']))
    V['L2'] = temp

    count += 1
    if delta < 0.0001:
        print(V)
        print(count)
        break;