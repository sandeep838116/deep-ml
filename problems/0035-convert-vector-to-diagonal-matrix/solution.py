import numpy as np

def make_diagonal(x):
    # Your code here
    n = len(x)
    mat = [[0 for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        mat[i][i]=x[i]
    
    return mat