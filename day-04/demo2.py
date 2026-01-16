from demo1 import add

# Hello demo1
             # Hello __main__ (যেহুতু এখানে demo2এ demo1 modules কে import করা হয়েছে)

# print("Demo2 says : " +  __name__) 

# print("Its is time to Calculate")

# demo1.main()


def fun1():
  add()
  print("from fun1")

def fun2():
  print("from fun2")




def main():
  fun1()
  fun2()

main()