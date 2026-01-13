x = ["Noman", 1, 2, 3, 4, 5]

for i in x:
  print(i, end=" ")
print()

#for loop using range
for i in range(10,21,1):
  print(i)


#for loop using range with decrement 
for j in range(1,21):
  if j%5 != 0:
    print(j)
    continue