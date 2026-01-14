#rectangle pattern 

"""
# # # # 
# # # #
# # # #
# # # #

"""


for i in range(4):
  for j in range(4):
    print("# ", end='')
  print()


#triangle pattern 

"""
#
# #
# # #

"""

for i in range(4):
  for j in range(i):
    print("# ", end='')
  print()


"""
# # # # 
# # # 
# # 
#
"""

for i in range(4,0,-1):
  for j in range(i):
    print("# ", end='')
  print()
