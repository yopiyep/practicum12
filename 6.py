def degree5(n):
    if n == 1:
        return 0
    if n < 1 or n % 5 != 0:
        return -1
    else:
        result = degree5(n // 5)
        if result == -1:
            return -1
        else:
            return result + 1