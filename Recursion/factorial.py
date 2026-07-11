def factorial(n):
    assert n >= 0, "Input must be a non-negative integer."
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
    
# stack: factorial(5) will call factorial(4), which will call factorial(3), which will call factorial(2), which will call factorial(1), which will call factorial(0). At that point, it will return 1 and then the stack will unwind, multiplying the numbers together for each level of recursion, resulting in 120.

factorial_result = factorial(-7)
print(factorial_result)