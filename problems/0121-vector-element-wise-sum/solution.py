def vector_sum(a, b):
    if len(a) != len(b):
        return -1

    return [a[i] + b[i] for i in range(len(a))]