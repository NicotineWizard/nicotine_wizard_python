# Looping through a list = for **** in 

magicians = ["alice", "david", "carolina"]
for magicians in magicians:
    print(magicians)

print("-------------------------------------------------------------------")
# Printed message for each dog!

dog_tricks = ["rufus", "freddie", "spot", "patch"]
for dog_tricks in dog_tricks:
    print(f"{dog_tricks.title()}, that was a good trick!\n")


# Add another printed message with \n

dog_tricks = ["rufus", "freddie", "spot", "patch"]
for dog_tricks in dog_tricks:
    print(f"{dog_tricks.title()}, that was a good trick!")
    print(f"I can wait to see the next trick, {dog_tricks.title()}.\n")


# Doing something after the loop ends = another printed message

dog_tricks = ["rufus", "freddie", "spot", "patch"]
for dog_tricks in dog_tricks:
    print(f"{dog_tricks.title()}, that was a good trick!")
    print(f"I can wait to see the next trick, {dog_tricks.title()}.\n")

print("That was a great dog show, thank you for coming everyone!")