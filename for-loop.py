"""
A for loop is a control flow statement that allows you to iterate over a sequence (like a list, tuple, or string) and execute a block of code for each item in the sequence.

for variable in sequence:
    # code to execute for each item

"""

# looping through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# looping through a string
for letter in "hello world":
    print(letter)

print("-----------------------------------------")

# range() function to loop a specific number of times
for x in range(5):
    print(x)  # Output: 0, 1, 2, 3, 4

print("-----------------------------------------")

# starting and ending values in range()
for number in range(2, 6):
    print(number)  # Output: 2, 3, 4, 5

print("-----------------------------------------")

# step value in range()
for number in range(0, 10, 2):
    print(number)  # Output: 0, 2, 4, 6, 8

print("-----------------------------------------")

#else clause in a for loop
for i in range(3):
    print(i)
else:
    print("Loop is done.")

print("-----------------------------------------")
# break and continue in a for loop

for i in range(10):
    if i == 5:
        continue  
    if i == 8:
        break   
    print(i)

print("-----------------------------------------")

"""mini-challenge:  for loop practice
student score analyzer:
1. Create a list of scores: [85, 92,67, 78, 95, 88]
2. create a variable called passing_score and set it to 70 or higher
3 use a for loop to go through each score in the list and print:
4. if the score is 70 or higher:
    - add 1 to the score
    - print "Score: [score] - Passed"
5. Otherwise:
    - print "Score: [score] - Failed"
6. After the loop:
    -print the total number of scores that passed
bonus: print "Excellent class performance!" 
if more than 5 or more students passed.
"""

scores = [85, 92, 67, 78, 95, 88] # Answer to step 1

passing_score = 70 # Answer to step 2

passed_count = 0

for score in scores: # Answer to step 3
    if score >= passing_score:
        score += 1
        print(f"Score: {score} - Passed")
        passed_count += 1 # Answer to step 4
    else:
        print(f"Score: {score} - Failed") # Answer to step 5

print(f"Total number of scores that passed: {passed_count}") # Answer to step 6

if passed_count >= 5:
    print("Excellent class performance!") # Bonus 

