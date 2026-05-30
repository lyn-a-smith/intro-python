# Dictionaries are used to store data values in key:value pairs.

student = {
    "name": "Leo",
    "age": 24,
    "major": "Computer Science",
}

print(student)

# Accessing values in a dictionary
print(student["name"])  # Output: Leo
print(student.get("major"))  # Output: Computer Science

# Adding a new key-value pair to the dictionary
student["graduation_year"] = 2025
print(student)

# Updating an existing value in the dictionary
student["age"] = 20
print(student)

# Removing a key-value pair from the dictionary
student.pop("major")
print(student)

#Checking if a key exists in the dictionary
if "name" in student:
    print("Key 'name' is in the student dictionary.")

# Nested dictionaries
students = {
    "student1": {
        "name": "Leo",
        "age": 22,
    },
    "student2": {
        "name": "Ale",
        "age": 21,
    }
}
print(students["student1"]["age"])  # Output: 22

"""mini-challenge: player profile
1. Create a dictionary called player with the following key-value pairs:
    -username: "Gamer123"
    -level: 5   
    -stats: ( stats should store another dictionary with the following key-value pairs:
        -health: 100
        -attack: 20
2. Print the player's username and level
3. Increase the player's level by 1 and print the updated level
4. Add a new key-value pair to the player's stats dictionary for gold with a value of 500
5. If the player's attack is 30 or higher:
    print("Strong player!") Otherwise, print("Needs more training!)
6. Remove the health key from the player's stats dictionary and print the updated stats
7. print the final player profile dictionary
    """
player = {
    "username": "Gamer123",
    "level": 5,
    "stats": {
        "health": 100,
        "attack": 20
    }
} # Answer to step 1

print(f"Username: {player['username']}, Level: {player['level']}") # Answer to step 2

player["level"] += 1
print(f"Updated Level: {player['level']}")  # Answer to step 3

player["stats"]["gold"] = 500 # Answer to step 4


if player["stats"]["attack"] >= 30:
    print("Strong player!")  
else:
    print("Needs more training!") # Answer to step 5

player["stats"].pop("health")
print(f"Updated stats: {player['stats']}") # Answer to step 6

print(f"Final player profile: {player}") # Answer to step 7



"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
----------------DICTIONARY HOMEWROK----------------
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""


print("1. Creating a dictionary:")
pet = {
    "name": "Buddy",
    "animal": "dog",
    "age": 3
}
print(f"Dictionary: {pet}")
print(f"Length: {len(pet)}\n")

print("2. Accessing values using keys:")
print(f"The pet's name is: {pet['name']}\n")

print("3. Adding new keys:")

pet["color"] = "brown"
print(f"Dictionary: {pet}")
print(f"Length: {len(pet)}\n")

print("4. Updating existing values:")
pet["age"] = 4
print(f"Dictionary: {pet}")
print(f"Length: {len(pet)}\n")

print("5. Removing keys:")
del pet["animal"]
print(f"Dictionary: {pet}")
print(f"Length: {len(pet)}\n")