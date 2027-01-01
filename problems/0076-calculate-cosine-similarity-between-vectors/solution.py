import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    n = len(v1)

    dot_pro = np.dot(v1,v2)
    mag_v1 = 0
    mag_v2 = 0

    for i in range(n):
        mag_v1+=(v1[i]*v1[i])
        mag_v2+=(v2[i]*v2[i])

    mag_v1 = np.sqrt(mag_v1)
    mag_v2 = np.sqrt(mag_v2)

    cosine = dot_pro/(mag_v1*mag_v2)

    return cosine