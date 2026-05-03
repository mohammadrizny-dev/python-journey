#a = "Hello"
#b = "World"
# After your code runs:
# a should be "World"
# b should be "Hello"

#a = a + b # "Hello" + "World" = "HelloWorld"
#b = a - b # "HelloWorld" - "World" = "Hello"
#a = a - b # "HelloWorld" - "Hello" = "World" 

#print(a)
#print(b)

a = "Hello"
b = "World"

print(f"before : a={a}, b={b}")
a, b = b, a
print(f"after : a={a}, b={b}")









