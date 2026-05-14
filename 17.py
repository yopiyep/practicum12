def function1(x):
    if x <= 1:
        return 0

    def is_prime_helper(divisor):
        if divisor * divisor > x:
            return 1
        if x % divisor == 0:
            return 0
        return is_prime_helper(divisor + 1)

    return is_prime_helper(2)