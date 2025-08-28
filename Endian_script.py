#This program helps you convert a phrase into little-endian and big-endian formats.

#Get a phrase from the user
user_phrase = input("Give me the phrase that you want to translate: ")

#Encode the user's input to UTF-8
user_phrase_utf = user_phrase.encode(encoding="utf-8")

#Converts the format to hexadecimal and makes it more readable by using uppercase letters.
big_endian = user_phrase_utf.hex().upper()
little_endian = user_phrase_utf[::-1].hex().upper() #reverse byte order

print(f"Your phrase: '{user_phrase}'")
print(f"Big Endian: '{big_endian}'")
print(f"Little Endian: '{little_endian}' ")
