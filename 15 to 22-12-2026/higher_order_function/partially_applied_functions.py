#topic partially applied functions
from functools import partial
def create_profile(name,domain):
     return name+domain
gmail_login=partial(create_profile,domain="@gmail.com")
yahoo_login=partial(create_profile,domain="@yahoo.com")

print(gmail_login("Mohankumar406"))
print(yahoo_login("lohanstar007"))