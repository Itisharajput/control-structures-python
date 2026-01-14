# Task 1: Checkin if a number is Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
  print(f"{num} is an Even number.")
else:
  print(f"{num} is an Odd number.")

# Task 2: Sum of numbers from 1 to 50

total = 0
for i in range(1,51):
  total += i

print(f"The sum of numbers from 1 to 50 is : {total}")
