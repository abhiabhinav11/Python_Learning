# taking two parameter input and make a summ of them
def sum(a=2, b=3):
    s = a + b
    print(s)


# here we take argument in call as input
sum(1)


cities = ["mumbai", "delhi", "pune", "kolkata", "chennai", "jodhpur", "kashmir"]


# element in list length print
def len_list(list):
    print(len(list))


len_list(cities)


# elemets in a list comes in a single line
def ele_list(list):
    for i in list:
        print(i, end=" ")


ele_list(cities)
print("\n")


# find the factorial of the number
def fact_num(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(fact)


fact_num(5)

# write a function to convert USD to INR


def converter(n):
    USD = 100
    INR = n * USD
    print(INR)


converter(45)


# make a function for odd and even


def odd_even(n):
    if n % 2 == 0:
        print("even number")
    else:
        print("odd number")


odd_even(29)
odd_even(20)


# now we solve some recurtion problems

# factorial


def fact(n):
    if n == 1 or n == 0:
        return 1
    return fact(n - 1) * n


print(fact(5))

# sum of n number


def sum_number(n):
    if n == 0:
        return 0
    return n + sum_number(n - 1)


print(sum_number(5))


# print all element of list and take list and index as a parameter


def list_ele(list, idx):
    if idx == len(list):
        return
    print(list[idx], end=" ")
    list_ele(list, idx + 1)


list_ele(cities, 0)
