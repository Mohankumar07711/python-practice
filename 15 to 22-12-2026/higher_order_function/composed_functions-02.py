#topic: composed functions problem 02
#problem: add gst 18% and then give 10% discount 

def gst(x):
     value=x*0.18
     return x+value
def discount(x):
     value=x*0.10
     return x-value
def overall(x):
     return discount(gst(x))
print(overall(3000))