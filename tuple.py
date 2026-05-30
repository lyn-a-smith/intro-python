# Tuples are used to store multiple items in a single variable.
# Tuples are ordered, unchangeable, and allow duplicate values.

my_tuple = ("apple", "banana", "cherry")
print(my_tuple)

# Accessing values in a tuple
print(my_tuple[0])  # Output: apple
print(my_tuple[2])  # Output: cherry
print(my_tuple[-1])  # Output: cherry

# checking if an item exists in a tuple
if "banana" in my_tuple:
    print("Yes, banana is in the tuple")

# len() function to get the number of items in a tuple
print(len(my_tuple))  # Output: 3

# single item tuple (note the comma)
single = ("water",)
print(type(single))  # Output: <class 'tuple'>
not_tuple = ("water")
print(type(not_tuple))  # Output: <class 'str'>

#nested tuples
tuple1 = ("A", "B", "C")
tuple2 = (1, 2, 3)
combine = (tuple1, tuple2)
print(combine)  # Output: (('A', 'B', 'C'), (1, 2, 3))


"""
mini-challenge: class quiz analyzer
you are analysing quiz scores stored in a tuple.

1. Create a tuple called quiz_scores with at least 6 uiz scores (integers).
2. Print the 1st 3 and the last 3 quiz scores using slicing.
3. Print the highest and lowest quiz scores using the max() and min() functions.
4. check if any score is below 70,
    - If there are scores below 70, print "Warning: At least one faoling scor!!"
    - Otherwise, print "All students passed!"
5. Creat a new tuple called "bonus scores" where each score is increased by 5 points.
6. Combine the original quiz_scores tuple with the bonus_scores tuple called "final_scores".
7. print the ttoal number of scores in the final_scores tuple using the len() function.

8 print teh last score in the final_scores tuple using negative indexing.
"""

quiz_scores = (85, 92, 78, 65, 90, 88) # Answer to 1

print(quiz_scores[:3])  
print(quiz_scores[-3:])  # Answer to 2

print(max(quiz_scores))  
print(min(quiz_scores))  # Answer to 3

if any(score < 70 for score in quiz_scores):
    print("Warning: At least one failing score!")
else:
    print("All students passed!")

bonus_scores = tuple(score + 5 for score in quiz_scores)  # Answer to 5

final_scores = (quiz_scores, bonus_scores)  # Answer to 6

print(len(quiz_scores) + len(bonus_scores))  # Answer to 7

print(final_scores[-1][-1])  # Answer to 8