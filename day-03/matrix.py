from numpy import *

arr = array([[1,2,3,4,5],[6,7,8,9,10]])

# print(arr) # [[ 1  2  3  4  5] [ 6  7  8  9 10]]


# check data type
# print(arr.dtype) # int64

#check dimension
print(arr.ndim) # 2 -> x, y dimension

#check shape (number column and row)
print(arr.shape) # (2, 5) -> 2 rows and 5 column


#check size 
print(arr.size) # 10 -> total element number

#flatten

arr1 = arr.flatten()
print(arr1) # [ 1  2  3  4  5  6  7  8  9 10] -> convert 2d array to 1d array

#reshape
arr2 = arr1.reshape(2,5)
print(arr2)

# creating a matrix 
m1 = matrix('1 2 3; 4 5 6;7 8 9')
m2 = matrix('1 2 3; 4 5 6;7 8 9')
print(m1)
print(m2)
print(diagonal(m1))

# matrix summation
sumOf2Matrix = m1 + m2
print(sumOf2Matrix)

#matrix multiplication
multiplyOf2Matrix = m1 * m2
print(multiplyOf2Matrix)