# Sets are unordered, unchangeable, and do not allow duplicate values.

fruits = {"apple", "banana", "cherry"}
print(fruits)

fruits = {"apple", "banana", "apple"}  # duplicate "apple" will be ignored
print(fruits)

# checking if an item exists in a set
print("banana" in fruits)  # Output: True``

# adding items to a set
fruits.add("orange")
print(fruits)

# adding multiple items to a set
fruits.update(["kiwi", "mango"])
print(fruits)

# removing items from a set
fruits.discard("water")  # removes "water" if it exists, does nothing if it doesn't
print(fruits)

fruits.remove("kiwi")  # removes "kiwi" if it exists, raises KeyError if it doesn't exist
print(fruits)

# set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))  # Output: {1, 2, 3, 4, 5, 6}
print(set1.intersection(set2))  # Output: {3, 4}
print(set1.difference(set2))  # Output: {1, 2}
print(set2.difference(set1))  # Output: {5, 6}

# mini challenge
"""MiniChallenge: Study Groups
Two study groups are preparing for an exam. 
1. create two sets:
    - group_a with students "Leo", "Sam", "Charlie", "David"
    - group_b with students "Nina", "Sam", "Eve", "Frank"
2. Print:
    - All students in either group (union)
    - Students in both groups (intersection)
    - Students only in group_a (difference)
4. add "Maya" to group a
5. Print the total number of unique students across both groups
6. If "Nina" is in both groups, print "Nina is in both groups!"
- Otherwise, print "Nina is not in both groups."
7. print the final list of students in group_a and group_b
"""

group_a = {"Leo", "Sam", "Charlie", "David"}
group_b = {"Nina", "Sam", "Eve", "Frank"}   # Answer to 1

print(group_a.union(group_b)) # Answer to 2
print(group_a.intersection(group_b))    # Answer to 2
print(group_a.difference(group_b))     # Answer to 2

group_a.add("Maya") 
print(group_a) # Answer to 4

print(len(group_a.union(group_b))) # Answer to 5

if "Nina" in group_a and "Nina" in group_b:
    print("Nina is in both groups!")
else:
    print("Nina is not in both groups.") # Answer to 6

print("Final list of students in group_a:", list(group_a)) # Answer to 7
print("Final list of students in group_b:", list(group_b)) # Answer to 7