def first_method():
    second_method()
    print("This is the first method.")
    
def second_method():
    third_method()
    print("This is the second method.")

def third_method():
    forth_method()
    print("This is the third method.")
    
def forth_method():
    print("This is the forth method.")


# stack: first_method() will call second_method(), which will call third_method(), which will call forth_method(). At that point, it will print "This is the forth method." and then the stack will unwind, printing the messages from the third, second, and first methods in order.
first_method()
