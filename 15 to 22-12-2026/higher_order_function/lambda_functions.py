#topic:labda function
#problem:

from functools import reduce
prices = [250, 900, 1200, 400, 1500, 2000, 750]

filter=list(filter(lambda x:x>1000,prices))
map=list(map(lambda x:x*0.90,filter))
reduced=reduce(lambda a,b:a+b,map)

print(filter)
print(map)
print(reduced)