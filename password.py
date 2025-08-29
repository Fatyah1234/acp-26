import random
import string

length = 12
characters = string.ascii_letters + string.digits
password = ''.join(random.sample(characters, length))
print(password)
