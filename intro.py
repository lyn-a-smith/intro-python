print("Hello, World from Python!")
print(2)
print(5+3)
print(True)

# shortcuts
# Ctrl + S to save
# ^ on arrow key in terminal to search through history
# tab to autocomplete

# multi line comment
"""
This is a multi line comment
tripple quotes let you write longer explanations without needing to comment each line
""" 

# Variables and Concatenation
name = "Angela"
age = 28
middle_name = "John"
last_name = "Scott"
print(name, age)
print("My name is " + name + " " + middle_name + " " + last_name + " and I am " + str(age) + " years old.")

"""
MiniChallenge:
Write a short story
Steps:
1. Create 5 variables using strings and numbers
2 use print() and concatenation to print the story in one line
3. Run the code to see the result
"""
# MiniChallenge Solution
character_name = "Alice"
character_age = 30  
character_job = "detective"
setting = "a small town"        
problem = "a mysterious disappearance"
print("Once upon a time, there was a " + character_job + " named " + character_name + " who lived in " + setting + ". One day, she was faced with " + problem + ". At the age of " + str(character_age) + ", she was determined to solve the case and bring justice to the town.")

# F-strings
place = "Disneyland"
activity = "riding roller coasters"
members = 5

print(f"Today we went to {place} and we did a lot of {activity}. It was {members} of us total.")

# multiline f-string
print(f"""Today we went to {place} and we did a 
      lot of {activity}. 
      It was {members} of us total.
      """)

#type function
print(type(place))  # <class 'str'>
print(type(age))  # <class 'int'>
print(type(True))  # <class 'bool'>

# casting (changing data types)
print(20 + int("20"))  # converts the string "20" to an integer and adds it to 20, resulting in 40
print(20 + age) 
print(20 + 2.98)  # converts the integer 20 to a float and adds it to 2.98, resulting in 22.98

# input function
user_name = input("Enter your username: ")
print(f"Hello, {user_name}!")

"""
Pizza Calculator Challenge:
1. Ask the user how many slices of pizza and how many people
2. use math operator to calculate how many slices each person gets
3. print the result with an f-string
"""
slices = int(input("How many slices of pizza? "))
people = int(input("How many people? "))
slices_per_person = slices / people
print(f"Each person gets {slices_per_person} slices of pizza.")