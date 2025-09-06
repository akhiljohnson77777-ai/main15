number = int(input("Enter a number: "))

count = 0
num = number


if num < 0:
    num = -num 


while num > 8:
    num = num // 10
    count = count + 1


if number == 0:
    count = 1


print("Number of digits: ", count)