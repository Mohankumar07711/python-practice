#higher order function type 2 problem 2 
# discount calculator

def calculate(discount):
     def apply(value):
          val=discount*value
          return value-val
     return apply
number=calculate(0.10)
print(number(1000))
      