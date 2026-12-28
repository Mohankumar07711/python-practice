#topic:composed functions 
def func1(x):
     return x*x
def func2(x):
     return x**x

def overall(x):
     return func1(func2(x))
print(overall(3))