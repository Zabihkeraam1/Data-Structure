def power(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent - 1)
    
# stack: power(2, 3) will call power(2, 2), which will call power(2, 1), which will call power(2, 0). At that point, it will return 1 and then the stack will unwind, multiplying the base by itself for each level of recursion, resulting in 8.

result = power(2, 3)
print(result)  # Output: 8