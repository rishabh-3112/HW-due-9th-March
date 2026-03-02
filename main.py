# Program to count digits using a while loop

num = int(input("Enter a number: "))
count = 0

# Make the number positive if it is negative
if num < 0:
    num = -num

# Count digits
while num != 0:
    num = num // 10
    count += 1

print("Total digits:", count)