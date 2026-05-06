import random

l = "abcdefghijklmnopqrstuvwxyz"
u = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
n = "0123456789"

all_characters = l + u + n

length = int(input("Enter password length: "))

password = "".join(random.choice(all_characters) for i in range(length))

password_list = list(password)
random.shuffle(password_list)

final_password = "".join(password_list)

print("Generated Password:", final_password)
#i used join, maam