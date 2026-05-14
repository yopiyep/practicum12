def maxlist(a):
    if len(a) == 1:
        return a[0]
    else:
        max_of_rest = maxlist(a[1:])
        return a[0] if a[0] > max_of_rest else max_of_rest

print(maxlist([3, 7, 2, 9, 1, 6]))  