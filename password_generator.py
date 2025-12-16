import random
import string

chars = string.ascii_letters + string.digits + string.punctuation

# Ask the user for the desired length
length = int(input("Enter Password length: "))

# use random.sample() to select chaaracters
password_list = random.sample(chars, length)

# Join the list into a single string 
password = "".join(password_list)

# Display the generated password
print("Generated Password: ", password)
