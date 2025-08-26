from cryptography.fernet import Fernet

#generate a key to be stored or shared
key = Fernet.generate_key()

with open('mykey.key', 'wb') as mykey:
    mykey.write(key)


