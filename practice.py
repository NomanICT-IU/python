strData = []
numData = []
def person(*d):
  for i in d:
    if type(i) == str:
      strData.append(i)
    else:
      numData.append(i)

person("Abdullah",10,"Al",20,"Noman",30)

result = " ".join(strData)
print(result)

lst = result.split()
print(lst)

print(strData)
print(numData)