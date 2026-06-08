"""
A while loop is a control flow statement that allows you to execute a block of code repeatedly as long as a certain condition is true.

while condition:
    # code to execute while the condition is true
"""

count = 1
while count <= 5:
    print("Count is:", count)
    count += 1

print("-----------------------------------------")

#using break to exit a while loop
number = 0

while True:
    print(number)
    number += 1
    if number == 3:
        break

print("-----------------------------------------")

# using continue to skip an iteration in a while loop

count = 0

while count < 5:
    count += 1
    if count == 3:
        continue  
    print(count)

print("-----------------------------------------")

# else clause in a while loop
count = 1

while count < 5:
    print(count)
    count += 1
else:
    print("Loop finished")

print("-----------------------------------------")

"""mini-challenge: while loop practice
guess the secret number:
1. Set a secret number  7).
2. Use a while loop to ask the user to guess the secret number.
3. if the guess is too low, print "Too low!"
4. if the guess is too high, print "Too high!"
5. if the guess is correct, print "Correct!" and exit the loop.
bonus: keep track of the number of attempts and print it when the user guesses correctly.
"""
secret_number = 7

attempts = 0

while True:
    guess = int(input("Guess the secret number: "))
    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct!")
        print(f"You guessed the number in {attempts} attempts.")
        break
