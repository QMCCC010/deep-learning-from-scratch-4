V = {'L1':0.0, 'L2':0.0}
new_V = V.copy()

"""
固定次数迭代
"""
# for _ in range(100):
#     new_V['L1'] = 0.5 * (-1 + 0.9 * V['L1']) + 0.5 * (1 + 0.9 * V['L2'])
#     new_V['L2'] = 0.5 * (0 + 0.9 * V['L1']) + 0.5 * (-1 + 0.9 * V['L2'])
#     V = new_V.copy()
#     print(V)

"""
阈值控制迭代
"""
count = 0 # 记录更新了几次
while True:
    new_V['L1'] = 0.5 * (-1 + 0.9 * V['L1']) + 0.5 * (1 + 0.9 * V['L2'])
    new_V['L2'] = 0.5 * (0 + 0.9 * V['L1']) + 0.5 * (-1 + 0.9 * V['L2'])

    # 更新量的最大值
    delta = max(abs(new_V['L1'] - V['L1']), abs(new_V['L2'] - V['L2']))
    
    V = new_V.copy()
    count += 1

    if delta < 0.0001:
        print(V)
        print(count)
        break