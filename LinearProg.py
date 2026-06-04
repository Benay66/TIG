__author__ = "Julen Benages Diaz"

import glpk
import numpy as np

def MaxGO(m, zeta, thetas):
    
    obj = [0.0] * m
    obj[0] = 1.0 / zeta[0]
    obj[1] = -1.0 / zeta[1]
    
    lp = glpk.LPX()
    lp.obj.maximize = True
    
    lp.rows.add(m)
    lp.cols.add(m)
    
    for i in range(m):
        lp.cols[i].bounds = 0.0, 50.0 * zeta[i]
    
    for i in range(m):
        lp.obj[i] = obj[i]
    
    rlower = np.random.uniform(0.0001, 0.0002, m)
    for i in range(m):
        lp.rows[i].bounds = rlower[i], 100.0
    
    ia = [0, m-1, 0] + [idx for i in range(1, m-1) for idx in [i, i]] + [m-1]
    ja = [idx for i in range(m) for idx in [i, i]]
    ar = [1.0/zeta[0], -1.0/zeta[0]]

    for i in range(1, m-1):
        ar += [-1.0/zeta[i], 1.0/zeta[i]]
    
    ar += [-1.0/zeta[m-1], (2 - np.exp(-np.min(thetas))) / zeta[m-1]]
    
    lp.matrix = list(zip(ia, ja, ar))
    
    return lp


def MinGO(distances, m, zeta, thetas):
    
    obj = [0.0] * m
    obj[0] = 1.0 / zeta[0]
    for i in range(1, m):
        obj[i] = -np.exp(-np.max(thetas[i]) * (distances[i] + 1)) / ((m - 1) * zeta[i])
    
    lp = glpk.LPX()
    lp.obj.maximize = False
    
    lp.rows.add(m)
    lp.cols.add(m)
    
    for i in range(m):
        lp.cols[i].bounds = 0.0, 50.0 * zeta[i]
    
    for i in range(m):
        lp.obj[i] = obj[i]
    
    rlower = np.random.uniform(0.0001, 0.0002, m)
    for i in range(m):
        lp.rows[i].bounds = rlower[i], 100.0
    
    ia = [0, m-1, 0] + [idx for i in range(1, m-1) for idx in [i, i]] + [m-1]
    
    ja = [idx for i in range(m) for idx in [i, i]]

    ar = [1.0/zeta[0], -1.0/zeta[0]]
    
    for i in range(1, m-1):
        ar += [-1.0/zeta[i], 1.0/zeta[i]]
    
    ar += [-1.0/zeta[m-1], (2 - np.exp(-np.min(thetas))) / zeta[m-1]]
    
    lp.matrix = list(zip(ia, ja, ar))
    
    return lp


def SimAB(m, zeta, thetas):
    
    obj = [0.0] * m
    obj[0] = 1.0 / zeta[0]
    obj[m-1] = -1.0 / zeta[m-1]
    
    lp = glpk.LPX()
    lp.obj.maximize = False
    
    lp.rows.add(m)
    lp.cols.add(m)
    
    for i in range(m):
        lp.cols[i].bounds = 0.0, 50.0 * zeta[i]
    
    for i in range(m):
        lp.obj[i] = obj[i]
    
    rlower = np.random.uniform(0.0001, 0.0002, m)
    for i in range(m):
        lp.rows[i].bounds = rlower[i], 100.0
    
    ia = [0, m-1, 0] + [idx for i in range(1, m-1) for idx in [i, i]] + [m-1]
    
    ja = [idx for i in range(m) for idx in [i, i]]
    
    ar = [1.0/zeta[0], -1.0/zeta[0]]
    
    for i in range(1, m-1):
        ar += [-1.0/zeta[i], 1.0/zeta[i]]
    
    ar += [-1.0/zeta[m-1], (2 - np.exp(-np.min(thetas))) / zeta[m-1]]
    
    lp.matrix = list(zip(ia, ja, ar))
    
    return lp


def select_func(G, distances, m, zeta, thetas):
    if G == 'max':
        return MaxGO(m, zeta, thetas)
    elif G == 'min':
        return MinGO(distances, m, zeta, thetas)
    elif G == 'sim':
        return SimAB(m, zeta, thetas)


def LinearProg(n, m, thetas, distances, G, type_distance, zeta):
    
    lp = select_func(G, distances, m, zeta, thetas)
    
    lp.interior()
    
    return lp
