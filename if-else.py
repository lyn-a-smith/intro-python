"""
mini-challenge: if-else statements
1 Ask the user for their age and store it in a variable called age
2. Ask the user if they have a valid ID (yes or no) and store the answer in a variable called has_id
3. Determine admission rules:
   - If the user is 21 or older and has a valid ID, print "Access granted. Welcome!"
    - If the user is 21 or older but does not have a valid ID, print "Access denied. Valid ID required."
    - If the user is under 21 but older than 18, print "Access limited."
    - otherwise, print "Access denied. You must be at least 18 years old."
4. create a variable called can_enter:
    - Set can_enter to True if the user is 21 or older and has a valid ID.
    - Set can_enter to False in all other cases.

Bonus: if can_enter is True, print "Welcome inside!" Otherwise, print "Please see front desk."

bonus 2: if the user enters a negative number for age, print "Invalid age entered."

"""


input_age = int(input("Please enter your age: "))
has_id = input("Do you have a valid ID? (yes or no): ").lower() 
can_enter = False

if input_age < 0:
    print("Invalid age entered.")
elif input_age >= 21 and has_id == "yes":
    print("Access granted. Welcome!")
    can_enter = True
elif input_age >= 21 and has_id == "no":
    print("Access denied. Valid ID required.")
elif 18 <= input_age < 21:
    print("Access limited.")
else:
    print("Access denied. You must be at least 18 years old.")

if can_enter:
    print("Welcome inside!")
else:
    print("Please see front desk.")

