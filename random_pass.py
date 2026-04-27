import random
import string
length=int(input("Enter Your password length: "))
char=string.ascii_letters
char+=string.digits
char+=string.punctuation
password=""
for i in range(length):
    next_char=random.choice(char)
    password+=next_char
print("Your Pasward is :",password)