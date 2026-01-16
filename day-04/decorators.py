#decorator function হওয়ার ৩ টা  শর্তঃ
# 1️⃣ Function কে parameter হিসেবে নেয় => def smart_func(func):
# 2️⃣ ভিতরে আরেকটা function (wrapper) বানায় => def inner(a,b):
# 3️⃣ Wrapper function return করে => return inner



def div(a,b):
  print(a/b)

def smart_func(func):

  def inner(a,b):
    if a<b:
      a,b = b,a
    func(a,b)
  return inner

res = smart_func(div)

res(4,2)
