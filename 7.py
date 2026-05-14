def nod(a, b):

    if a < b:
        return nod(b, a)
    if b == 0:
        return a

    return nod(b, a % b)