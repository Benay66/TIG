__author__ = "Julen Benages Diaz"

import numpy as np
import time
from LinearProg import LinearProg
from Z import Zvalue

def generateCOP(n, m, FileSigma, FileDistances, FileTheta, G, typeDistance, FileOut):
    
    np.random.seed(int(time.time()))
    
    ConsensusPerms = np.loadtxt(FileSigma, dtype=int).reshape(m, n)
    distances = np.loadtxt(FileDistances)
    thetas = np.loadtxt(FileTheta).reshape(m, n-1)
    
    zeta = Zvalue(n, m, thetas, typeDistance)
    
    lp = LinearProg(n, m, thetas, distances, G, typeDistance, zeta)
    x = [lp.cols[i].primal for i in range(m)]
    
    with open(FileOut, 'w') as f:
        for i in range(m):
            perm_str = '   '.join(map(str, ConsensusPerms[i]))
            fitness = x[i] / zeta[i]
            theta_str = '   '.join(map(str, thetas[i]))
            f.write(f"{perm_str}   {fitness:.6f}   {theta_str}\n")
