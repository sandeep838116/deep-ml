def matrixmul(a: list[list[int | float]],
              b: list[list[int | float]]) -> list[list[int | float]]:
    if not a or not b or len(a[0]) != len(b):
        return -1
    m = len(a)  #row
    n = len(b[0])
    p = len(a[0])   #col
    res = [[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            res[i][j] = sum(a[i][k] * b[k][j] for k in range(p))
    return res