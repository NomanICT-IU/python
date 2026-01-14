nums = [12,1,31,51]

for num in nums:
  if num % 5 == 0:
    print(num)
    break
else:
  print("Not Found")


# check prime number 
num1 = 7

for i in range (2,num1,1):
  if num1 % i == 0:
    print(num1, "is not a prime number")
    break

else:
  print(num1, "is a prime number")