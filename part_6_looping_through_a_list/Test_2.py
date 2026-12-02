# Test 2.1 = PIZZA LOOP

pizza_toppings = ["ham & pineapple", "cheese", "meat-feast"]

for pizza_topping in pizza_toppings:
    print(f"I like, {pizza_topping.title()} pizza.")
print("I family enjoys eating pizza!\n")
print(f"{pizza_toppings[0].title()}, is a pizza topping my wife enjoys.\n")
print(f"{pizza_toppings[1].title()}, is my son's favourite pizza topping.\n")
print(f"{pizza_toppings[2].title()}, is a pizza topping I love the most!\n")

# Test 2.2 = Animals loop

animals = ["cats", "dogs", "horse"]
for animal in animals:
    print(f"{animals[0].title()}, is fluffy animal")
    print(f"{animals[1].title()}, is a short haired animal")
    print(f"{animals[2].title()}, is a fast animal")

print(f"Each of these animals {animals[0].title()}, {animals[1].title()} and {animals[2].title()}, are quadrupeds")