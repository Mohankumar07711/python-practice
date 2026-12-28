# higher order function
#TYPE 1:  Takes another funtion as argument
def capitalize(message):
     return message.upper()
def smallletter(message):
     return message.lower()
def overall(func,cont):
      return func(cont)
print(overall(capitalize,"it turns into capital letters"))
print(overall(smallletter,"EVERY LETTERS CONVERTED INTO SMALL"))