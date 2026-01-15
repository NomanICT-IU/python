
# global variable
a = 10

def something():

  x = globals()['a']
  a = 15
  # print("in fun", a)
  globals()['a'] = 16

something()

# print("outside", a)


# pass list to a function

lst = [20,25,14,19,24,28,47,26]

def count(lst):
  even = 0
  odd = 0
  for i in lst:
    if i % 2 == 0:
      even += 1
    else:
      odd+= 1
  return even,odd

even, odd = count(lst)

print("Total even number are: {} Total odd number are: {}".format(even,odd)) #using format function for formatting 