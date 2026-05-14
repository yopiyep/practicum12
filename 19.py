def count(a, b):
    if a == b:
        return 1

    if a > b:
        return (a // b) + count(a % b, b)
    else:
        return (b // a) + count(a, b % a)