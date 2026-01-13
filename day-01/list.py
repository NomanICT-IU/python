# list is a mutable
# list is a collection of values. it's can be store similar data type or dissimilar data type


#list of numbers

numbers = [1,2,3,4,5,6,7]

print(numbers) #[1, 2, 3, 4, 5, 6, 7]


#array of string

names = ["Abdullah", "Al", "Noman"]

print(names) #['Abdullah', 'Al', 'Noman']

# array of number + string 

values = [2.4 ,"Abdullah", 5, "Al", 8,"Noman"] #

print(values ) #[2.4, 'Abdullah', 5, 'Al', 8, 'Noman']

# append method

values.append(45)
print(values) #[2.4, 'Abdullah', 5, 'Al', 8, 'Noman', 45]

#insert method
values.insert(2,100)
print(values) #[2.4, 'Abdullah', 100, 5, 'Al', 8, 'Noman', 45]

#remove method
values.remove(100)
print(values) #[2.4, 'Abdullah', 5, 'Al', 8, 'Noman', 45]

#pop method
values.pop(1)
print(values) #[2.4, 5, 'Al', 8, 'Noman', 45]

deleteValue = values.pop() 
print(deleteValue) #45 [last e j value ta add hobe, sei value ta k remove kore]

#delete method
del values[2:] 
print(values) #45 [2.4, 5]


#extend method
values.extend([100,200])
print(values) #[2.4, 5, 100, 200]

#min method
print(min(values)) #2.4

#max method
print(max(values)) # 200

#sum method
print(sum(values)) # 307.4


#sort method
values.sort()
print(values) # [2.4, 5, 100, 200]