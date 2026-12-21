# Topic 13: Modules & Libraries
# New Problem: Use the datetime module to display the current date and time,
# and use the random module to generate a random number between 1 and 100.

import datetime
import random

# Current date and time
now = datetime.datetime.now()
print("Current date and time:", now)
print("Today's date:", now.date())
print("Current time:", now.time())

# Random number between 1 and 100
random_number = random.randint(1, 100)
print("Random number between 1 and 100:", random_number)
