from numpy import *

# arr = array([1,2,3,4,5])

# adding something each element of an array
# arr = arr + 5

# print(arr)


# adding two array
# arr1 = array([1,2,3,4,5])
# arr2 = array([1,2,3,4,5])

# arr3 = arr1 + arr2
# print(arr3)


# sqrt 
# print(sqrt(arr3))

# max
# print(max(arr3))

# concatenate
# print(concatenate([arr1, arr2]))

# orgArr = array( [ 2 , 4 , 6 , 8 ,10])

# copyArr = orgArr # [mutable process, share same address]


# print(id(orgArr)) # 2067802078544
# print(id(copyArr)) # 2067802078544

# print(copyArr ) # [ 2  4  6  8 10]

# copyArr[1] = 6
# print(orgArr) # [ 2  6  6  8 10] {change original array}

# shallow copy {If we change any value of the copied array, it also changes the original array, and vice versa.}

# orgArr = array( [ 2 , 4 , 6 , 8 ,10])

# shallowCopy = orgArr.view()

# print(id(shallowCopy))  # 1940268608720
# print(id(orgArr)) # 1940268606800 {unique memory address}

# print(orgArr) # [ 2  4  6  8 10]
# print(shallowCopy) # [ 2  4  6  8 10]

# shallowCopy[1] = 6

# print(orgArr) # [ 2  6 6  8 10]
# print(shallowCopy) # [ 2  6 6  8 10]



#deep copy

orgArr = array( [ 2 , 4 , 6 , 8 ,10])

deepCopy = orgArr.copy()

print(deepCopy) # [ 2  4  6  8 10]


print(id(orgArr)) # 2036238420752
print(id(deepCopy)) # 2036559215472

deepCopy[0] = 6

print(orgArr) # [ 2  4  6  8 10]
print(deepCopy) # [ 6  4  6  8 10]