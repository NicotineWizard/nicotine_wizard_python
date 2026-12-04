# Using range functions = range()

for value in range(1, 5):
    print(value)

# This prints 1 to 4, as Python uses off-by-one behaviour

# We can make a list function = list() and wrap this list around the range = range() function. The output will be a list of numbers

numbers = list(range(1, 6))
print(numbers)

# We can use range function to skip numbers, if we use a third arugment

even_numbers = list(range(2, 11, 2))
print(even_numbers)

# we can even do square numbers

squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)

print(squares)

# You can also use "squares.append(value**2)" example below

squares_1 = []
for value in range(1,11):
    squares_1.append(value**2)

print(squares_1)

# We can reduce this even more by using List Comprehensions and doing it with one line of code

squares_2 = [value**2 for value in range(1, 11)]
print(squares_2)