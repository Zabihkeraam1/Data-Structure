def reverse_string(string) -> str:
    if len(string) == 0:
        return string
    else:
        return string[-1] + reverse_string(string[:-1])
    
# stack: reverse_string("hello") will call reverse_string("hell"), which will call reverse_string("hel"), which will call reverse_string("he"), which will call reverse_string("h"), which will call reverse_string(""). At that point, it will return an empty string and then the stack will unwind, concatenating the characters in reverse order, resulting in "olleh".

# result = reverse_string("hello")
# print(result)

string = "hello"
print(string[:-1])

