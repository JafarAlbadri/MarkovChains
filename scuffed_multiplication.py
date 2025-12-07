import numpy as np

strategy_1 = np.array([
#    RR   RP   RS   PR   PP   PS   SR   SP   SS
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3], # R
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3], # P
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3]  # S
])
strategy_2 = np.array([
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3],
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3],
    [1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3, 1/3]
])


def mult(m1, m2):
    out = np.zeros((9, 9))
    for k in range(9):
        for i in range(3):
            for j in range(3):
                l = 3 * j + i
                out[l, k] = m1[j, k] * m2[i, k]
    return out

print(mult(strategy_1, strategy_2))
