from generatorCOP import generateCOP

generateCOP(
    n=8,                          # tamaño de la permutación
    m=11,                          # número de óptimos locales
    FileSigma='ConsensusPerms.txt',        # fichero con las consensus permutations
    FileDistances='distancesKendall.txt', # fichero con las distancias
    FileTheta='Thetas.txt',        # fichero con los spread parameters
    G='max',                      # 'max', 'min' o 'sim'
    typeDistance='K',             # 'K' para Kendall-tau, 'C' para Cayley
    FileOut='output.txt'          # fichero de salida
)