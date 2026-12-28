#topic:higher order function type1 problem 2 
#problem:create a two function one ruturn multiply of two another return square value
 
def double(n):
    return n*2
def square(n):
    return n*n
def calculate(func,value):
    return func(value)
print(calculate(double,4))
print(calculate(square,8))