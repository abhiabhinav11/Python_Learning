# pattern printing in python

# this is a simple pattern printing program in python using nested loops
# look like a triangle, square, and other shapes
#  *
#  **
#  ***

for i in range(1, 6):
    for j in range(1, 6):
        print("*", end="")
    print()

print()


for i in range(1, 6):
    for j in range(1, 6):
        print(j, end=" ")
    print()

print()


for i in range(1, 6):
    for j in range(1, 6):
        print(i, end=" ")
    print()

print()


for i in range(5, 0, -1):
    for j in range(1, 6):
        print(i, end=" ")
    print()


print()

n = int(input("enter the number : "))
for i in range(1, n + 1):
    for j in range(1, 6):
        print(i, end=" ")
    print()


print()

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


print()

for i in range(1, 6):
    for j in range(1, i + 1):
        print(i, end=" ")
    print()

print()

for i in range(1, 6):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()


print()


for i in range(5, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

print()


for i in range(1, 6):
    for j in range(5, i - 1, -1):
        print(j, end=" ")
    print()

print()

for i in range(1, 6):
    for j in range(i, 5):
        print(" ", end=" ")
    for k in range(1, i + 1):
        print("*", end=" ")
    print()


print()

for i in range(1, 6):
    for j in range(i, 5):
        print(" ", end=" ")
    for k in range((i * 2) - 1):
        print("*", end=" ")
    print()


print()


for i in range(1, 6):
    for j in range(i, 5):
        print(" ", end=" ")
    for k in range((i * 2) - 1):
        print("*", end=" ")
    print()
for i in range(4, 0, -1):
    for j in range(5, i, -1):
        print(" ", end=" ")
    for k in range((i * 2) - 1):
        print("*", end=" ")
    print()
