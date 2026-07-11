# Fibonacci sequence is a series of numbers where each number is the sum of the two preceding ones, usually starting with 0 and 1. The sequence goes: 0, 1, 1, 2, 3, 5, 8, 13, 21, and so on.

def fibonacci(n):
    assert n >= 0, "Input must be a non-negative integer."
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
    
# stack: fibonacci(5) will call fibonacci(4) and fibonacci(3), which will call fibonacci(2) and fibonacci(1), and so on, until it reaches the base cases of fibonacci(0) and fibonacci(1). At that point, it will return the values and then the stack will unwind, summing the results for each level of recursion, resulting in 5.

fibonacci_result = fibonacci(5)
print(fibonacci_result)