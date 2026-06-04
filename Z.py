__author__ = "Julen Benages Diaz"

import numpy as np
import math

def zi(n, thetai, type_distance):
    
    psiTotal = 1.0
    
    if type_distance == 'K':
        for i in range(1, n):
            psiTotal *= ((1 - math.exp(-1 * (n - i +1) * thetai[i-1])) / (1 - math.exp(-1 *thetai[i-1])))
            
    elif type_distance == 'C':
        for i in range(1, n):
            psiTotal *= (1 + (n - i) * math.exp(-1 * thetai[i-1]))
            
    return psiTotal

def Zvalue(n, m, thetas, type_distance):
    
    z = np.zeros(m)
    for i in range(m):
        z[i] = zi(n, thetas[i], type_distance)
    return z
