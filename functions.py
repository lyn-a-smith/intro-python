"""
def functions(parameter):
    pass
"""

def my_function():
    print("This is my function!")

my_function()  

# funtions with parameters
def print_full_name(fname, lname):
    print(f"The name is: {fname} {lname}")

print_full_name("Leo", "Flores")  # Output: The name is: Leo Flores

#functions with return values
def get_full_name(fname, lname):
    return f"{fname} {lname}"
full_name = get_full_name("Leo", "Flores")
print(full_name)  # Output: Leo Flores

# functions with default parameters
def greet(name="Student"):
    print(f"Hello, {name}! Welcome to the class.")

greet()  # Output: Hello, Student! Welcome to the class.

#mini-challenge: movie ticket price calculator
""" Create a function called calculate_ticket_price:
1. the function should accept:
    - age (integer)
    - is_student (boolean)
2. ticket priing rules:
    - children under 13: $8
    - 13 to 64: $12
    - 65 and older: $10
3. If student is true:
    - apply a $2 discount to the ticket price
4. reutn the final ticket price
5. call the function twice:
    - one regular customer (age 30, not a student)
    - one student customer (age 20, is a student)
6. print the ticket prices for both customers"""

def calculate_ticket_price(age, is_student): # Answer to step 1
    if age < 13:
        price = 8
    elif 13 <= age < 65:
        price = 12
    else:
        price = 10 # Answer to step 2

    if is_student:
        price -= 2  # Answer to step 3

    return price # Answer to step 4

regular_price = calculate_ticket_price(30, False)
student_price = calculate_ticket_price(20, True)    # Answer to step 5


print(f"Regular customer ticket price: ${regular_price}")
print(f"Student customer ticket price: ${student_price}") # Answer to step 6