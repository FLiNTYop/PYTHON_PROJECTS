import random
import string

char = string.punctuation + string.digits + string.ascii_letters + " "
##add + " " for extra whitespace char
##the progranm wont run without the " " if the input contains spaces
print(char)
char  = list(char)  #converted to list
key = char.copy()   #create a copy of the char  list

random.shuffle(key)


print(f"chars {char}")
print(f"Keys {key}")
print(char)

#encrypt

plain_text = input("Enter the desired statement : ")
cipher_text = ""

for letter in plain_text:
    index = char.index(letter)
    cipher_text += key[index]

print(f"Original message : {plain_text}")
print(f"Cipher text : {cipher_text}")

##Decrypt

cipher_text = input("Enter the cipher text : ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += char[index]

print(f"Cipher text : {cipher_text}")
print(f"Plaine text : {plain_text}")