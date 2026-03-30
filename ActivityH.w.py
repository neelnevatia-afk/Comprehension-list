# Step 1: Take a number from the user
n = int(input("Enter how many numbers you want in the list: "))

# Step 2: Create a list with all the given numbers
numbers = []
for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("Original number list:", numbers)

# Step 3: Create a list of fruits with capitalized first letters
fruits = ["apple", "banana", "mango", "grapes", "orange"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Capitalized fruits list:", capitalized_fruits)

# Step 4: Create an updated list (combine both lists)
updated_list = numbers + capitalized_fruits
print("Updated combined list:", updated_list)