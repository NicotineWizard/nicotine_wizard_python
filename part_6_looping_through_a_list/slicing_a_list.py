# slicing_a_list = [0:0]

players = ["charles", "martin", "amy", "sarah", "santa"]
print(players[0:3])

players = ["charles", "martin", "amy", "sarah", "santa"]
print(players[1:4])

players = ["charles", "martin", "amy", "sarah", "santa"]
print(players[0:5])

players = ["charles", "martin", "amy", "sarah", "santa"]
print(players[:5])

# looping through a slice

players = ["charles", "martin", "amy", "sarah", "santa"]
print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())


# Copying a list

my_foods = ["pizza", "burger", "ribs"]
friend_food = my_foods[:]

print("My favourite foods are:")
print(my_foods)

print("\nMy friends favourite foods are:")
print(friend_food)

# appending the list

my_foods = ["pizza", "burger", "ribs"]
friend_food = my_foods[:]

my_foods.append("Pasta")
friend_food.append("Sunday Roast")

print("My favourite foods are:")
print(my_foods)

print("\nMy friends favourite foods are:")
print(friend_food)