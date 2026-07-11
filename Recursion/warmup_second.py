def recursive_method(n):
    if n < 1:
        print("Recursion ends.")
    else: 
        recursive_method(n - 1)
        print(f"Recursion level: {n}")

# stack: recursive_method(5) will call recursive_method(4), which will call recursive_method(3), and so on, until it reaches recursive_method(0). At that point, it will print "Recursion ends." and then the stack will unwind, printing the recursion levels from 1 to 5.
recursive_method(5)