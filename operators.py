# Arithmetic operators - math operations

x = 1
y = 2
res = 0

res = x + y  # addition
print(res)

res = x - y  # subtraction
print(res)

res = x * y  # multiplication
print(res)  

res = x / y  # division
print(res)  # 0.5

res = x % y  # modulus (remainder)
print(res)  # 1

res = x ** y  # exponentiation (x raised to the power of y)
print(res)  # 1

res = x // y  # floor division (division that rounds down to the nearest whole number)
print(res)  # 0

# Assignment operators - used to assign values to variables
# +=, -=, *=, /= (shorthand for x = x + y, x = x - y, etc.)

x = 5
x += 5  # equivalent to x = x + 5
x -= 3  # equivalent to x = x - 3
x *= 3  # equivalent to x = x * 3
x /= 3  # equivalent to x = x / 3
print(x) 

# Comparison operators - used to compare values and return a boolean (True or False)
# ==, !=, >, <, >=, <=

# logical operators - used to combine boolean expressions
# and, or, not

x = 3
y = 10
z = 10
print(x == y and y == z)  # False and True -> False
print(x == y or y == z)   # False or True -> True
print(not x == y)          # not False -> True

# Identity operators - used to compare the memory location of two objects
# is, is not

x = 3
y = 3
print(x is y)  # True (small integers are cached by Python)
print(x is not y)  # False

# Membership operators - used to check if a value is in a sequence (like a string, list, or tuple)
# in, not in
x = [1, 2, 3, 4, 5]
print(3 in x)  # True
print(9 not in x)  # True