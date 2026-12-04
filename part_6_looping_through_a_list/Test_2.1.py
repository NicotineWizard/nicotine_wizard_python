# 2.3 = Count to Twenty

for value in range(1, 21):
    print(value)

# 2.4 = ONE MILLION

one_million = list(range(1, 1_000_001))
print(one_million)

# 2.5 =  Summing a million

print(min(one_million))
print(max(one_million))
print(sum(one_million))

# 2.6 = Odd numbers

odd_number = list(range(1, 21, 2))
print(odd_number)

# 2.7 = Threes

threes = []
for value in range(3, 30):
    three = value * 3
    threes.append(three)

print(threes)

# 2.8 = Cubes

cubes = []
for value in range(1, 11):
    cube = value **3
    cubes.append(cube)

print(cubes)

# 2.9 = Cube Comprehension

cube_2 = [value**3 for value in range(1, 11)]
print(cube_2)