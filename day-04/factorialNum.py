
# using recursion function
"""
Docstring for day-04.factorialNum

step - 1: input = 5
        : output = 120 => 5*4*3*2*1
step - 2: function
step - 2: def fact(n)
        : if(n==1) return n
        : return n * factorialNum(n-1)
"""

number = int(input("Enter the factorial Number: "))
def fact(n):
  if(n==1):
    return n
  return n * fact(n-1)

result = fact(number)

print(result)


# using for loop
"""
Docstring for day-04.factorialNum

step - 1: input = 5
        : output = 120 => 1*2*3*4*5

step - 2: function,for
step - 2: def fact(n)
        : r = 1;
        : for i in range(1,n+1)
        : return n
"""
input = int(input("Enter the factorial Number: "))
def fact1(n):
  r = 1
  for i in range(1,n+1):
    r*=i
  return r

result1 = fact1(input)
print(result1)