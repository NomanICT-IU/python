#python e 2ta variables jodi same data store kore tahole variable 2 tae address same hobe

a = 10

print(id(a)) # 140705089287576

b = a

print(id(b)) # 140705089287576

a = 9

print(id(a)) # 140705089287544

print(type (a)) # <class 'int'>