def numbers(x):
    print(x % 10) or numbers(x // 10) if x >= 10 else print(x)
