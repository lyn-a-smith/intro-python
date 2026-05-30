# lists are created using square brackets []

my_list = [10, 20, 30, 40, 50]
print(my_list)  # [10, 20, 30, 40, 50]

# list can contain different data types
mixed_list = [1, "apple", 3.5, True]
print(mixed_list)  # [1, 'apple', 3.5, True]

# accessing list elements using indexing (starts at 0)
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # "apple"
print(fruits[2])  # "cherry"

# negative indexing (starts from the end)
print(fruits[-1])  # "cherry"

# modifying list elements
fruits[1] = "mango"
print(fruits)  # ["apple", "mango", "cherry"]

# Adding elements to a list
fruits.append("orange")  # adds "orange" to the end of the list
print(fruits)  # ["apple", "mango", "cherry", "orange"]

fruits.insert(1, "kiwi")  # inserts "kiwi" at index 1
print(fruits)  # ["apple", "kiwi", "mango", "cherry", "orange"]

# Removing elements from a list
fruits.remove("apple")  # removes "apple" from the list
print(fruits)  # ["kiwi", "mango", "cherry", "orange"]

fruits.pop()  # removes the element at index -1 ("orange")
print(fruits)  # ["kiwi", "mango", "cherry"]

# looping through a list
for fruit in fruits:
    print(fruit)

# checking if an element is in a list
if "mango" in fruits:
    print("Mango is in the list!")

# list length
print(len(fruits))  # 3

# mini challenge
"""MiniChallenge:
1. Create a list of 4 favorite movies 
2. Replace the second movie with a new one
3. Remove one movie by value or index
4. Print the final list
5. Print the length of the final list"""

# MiniChallenge Solution
fav_movies = ["Inception", "The Matrix", "Interstellar", "The Dark Knight"]
fav_movies[1] = "The Lord of the Rings"  
fav_movies.pop(2) 
print(fav_movies)  
print(len(fav_movies))  



"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
----------------LISTS HOMEWORK----------------
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""

print("1. Creating a list:")
pets = ["dog", "cat", "rabbit", "hamster"]
print(f"List: {pets}")
print(f"Length: {len(pets)}\n")

print("2. Accessing items by index:")
print(f"The pet at index 1 is: {pets[1]}\n")

print("3. Replacing values:")
pets[2] = "guinea pig"
print(f"List: {pets}")
print(f"Length: {len(pets)}\n")

print("4. Removing items (by value):")
pets.remove("hamster")
print(f"List: {pets}")
print(f"Length: {len(pets)}\n")

print("5. Removing items (by index):")
pets.pop(0)
print(f"List: {pets}")
print(f"Length: {len(pets)}\n")