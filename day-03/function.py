#return from function

def sub_add(a,b): # here a, b are called formal arguments
  c = a - b
  d = a + b
  return c, d


num1 = 5
num2 = 4
result1, result2 = sub_add(num1, num2) # here num1, num2 are called actual arguments

print(result1, result2)



#Actual arguments
# There are four types of actual arguments 
# position

def person(name,age):
  print(name, end=" ")
  print(age)

person("noman",28)


#keyword

def person(name,age):
  print(name, end=" ")
  print(age)

person(age = 26,name = "noman")

#default

def person(name,age = 20):
  print(name, end=" ")
  print(age)

person(name = "noman")
person("noman")


#variable length

def sum(a,*b):
  c = a
  for i in b:
    c = c + i
  print(c)

sum(1,2,3,4,5,6,7,8,9,10)


# variable length with keyword

def person(name, **data):
  print(name)
  for i, j in data.items():
    print(i, j)

person('Noman',age = 28, city = "Mumbai")


