def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    if len(a) != len(b):
        return -1
    n = len(a)
    res =[0]*n
    for i in range(n):
        res[i] = a[i]+b[i]
    return res
