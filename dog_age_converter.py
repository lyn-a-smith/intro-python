# header
print ("-------------- Dog Age Converter --------------")

# Ask the user for their dog's age in human years and convert the input into an integer
human_years = int(input("Enter your dog's age in human years: "))

# Multiply the age by 7 to convert it into dog years and store it in a variable
dog_years = human_years * 7

# Use an f-string to display a clear message with the result
print(f"Your dog is {dog_years} years old in dog years!")