# higher order function 
#TOPIC 2 : return another function as output 

def email(id):
     def name(username):
           return f"{username}{id}"
     return name

value=email("@gmail.com")
print(value("mohankumarmurugesan406"))