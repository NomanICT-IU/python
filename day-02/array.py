#Signed char হলো এমন একটি ডাটা টাইপ যা, positive, negative,zero এই ৩ ধরনের মান রাখতে পারে. Range -128 to 127

#Signed char হলো এমন একটি ডাটা টাইপ যা, positive, zero এই 2 ধরনের মান রাখতে পারে. Range 0 to 255

#float -> 4 byte (32 bit)

#double -> 8 byte (64 bit)


from array import *

vals = array('i',[1,2,3,4,5,6])

vals.reverse()

#formula - 01
for i in range(len(vals)):
  print(vals[i])

#formula - 02
for e in vals:
  print(e)


#create a new array from existing array
vals1 = array('i',[1,2,3,4,5,6])

newVals = array(vals1.typecode ,(a for a in vals1) )

print("printing a new array values: ")

for b in newVals:
  print(b)


#user define array

n = int(input("Enter the length of Array : "))
arr = array('i',[])


for i in range(n):
  x = int(input("Enter the value of Array : "))
  arr.append(x)

print(arr)

# value check

val = x = int(input("Enter the value for search : "))
k = 0
for j in arr:
  if j == val:
    print("Math the search value")
    break
  k+=1
else:
   print("Sorry! searching value are not there")

