num = int(input("enter a number"))
sum = 0

while num > 0:
    sum = num % 10 + sum
    num = num/10

print(int(sum))