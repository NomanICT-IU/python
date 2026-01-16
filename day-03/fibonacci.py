"""
Docstring for day-03.fibonacci
step - 1: input: 0 1
        : output: 0 1 1 2 3 5 8 13

step - 2: list,expand, join().map()

step - 3: take a list with 2 element [0,1]
        : number of fibonacci series
        : s = 0
        : using a loop 
        : n1 = i
        : n2 = i+1
        : s = n1 + n2
        : list.expand(s).join("")
"""

def fib(n):
    lst = [0, 1]

    for i in range(n - 2):
        lst.append(lst[i] + lst[i + 1])

    return lst

result = fib(7)

s = ' '.join(map(str, result))
print(s)
