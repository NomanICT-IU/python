"""
Docstring for day-01.dataType
There are several types of data type. These are :
None
Numeric
List
Tuple
Set
String
Range
"""

#None (nothing, others language e null use kora hoy)

#Numeric (int, float, complex, bool)

#int 
print(type (3)) # <class 'int'>

#float 
print(type (3.14)) # <class 'float'>

#complex 
num = 6 + 9j
print(type (num)) # <class 'complex'>

#bool
num = True
print(type (num)) # <class 'bool'>


#type conversion

# int to float
num1 = 3
print(type (num1)) #<class 'int'>
intToFloat = float(num1)
print(intToFloat) #3.0
print(type (intToFloat)) #<class 'float'>


# float to int
num2 = 3.14
print(type (num2)) # <class 'float'>
floatToInt = int(num2)
print(floatToInt) # 3
print(type (floatToInt)) # <class 'int'>


# complex
complexNum = complex(num1,num2)
print(complexNum) # (3+3.14j)
print(type (complexNum)) # <class 'complex'>