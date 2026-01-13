data = {1:"abdullah", 2:'al', 4:"Noman"}
print(data) #{1: 'abdullah', 2: 'al', 4: 'Noman'}

#get data form dictionary

print(data.get(4)) # Noman


#default value 
print(data.get(2, "Not Found")) # Not Found

#zip method 

keys = ['navin','kiran','Harsh']
values = ['Python','Java',"Java"]

data = dict(zip(keys,values))
print(data) # {'navin': 'Python', 'kiran': 'Java', 'Harsh': 'Java'}

# adding value in an existing dictionary

data['Noman'] = "JavaScript"

print(data['Noman'])
print(data) # {'navin': 'Python', 'kiran': 'Java', 'Harsh': 'JS', 'Noman': 'JavaScript'}

# nested dictionary and list are store in a dictionary

values = {'JS' : "Atom", 'CS' : "VS" , "python" : ["Pycharm", "sublime"], "Java" : {"JSE" : "Netbeans" ,"JEE" :"Eclipse"}}

print(values['Java'])

