# List for inputs
numbers_list = []

# Input ten numbers
for i in range(10):
    number_input = int(input("Enter a number: "))
    numbers_list.append(number_input)

# Print distinct numbers
for number in numbers_list:
    if numbers_list.count(number) == 1:
        print(number)