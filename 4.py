def sum_progress(a1:float, r: float, n: int) -> float:
    an = a1 + r * (n -1)
    if n == 1:
        return a1
    return sum_progress(a1, r, n - 1) + an
print(sum_progress(3, 7, 4))