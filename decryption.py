from cryptography.fernet import Fernet

with open('mykey.key', 'rb') as mykey:
    key = mykey.read()

f = Fernet(key)

with open('enc_video.mp4', 'rb') as encrypted_file:
    encrypted = encrypted_file.read()

decrypted = f.decrypt(encrypted)

with open('decrypted_file3.mp4', 'wb') as decrypted_file:
    decrypted_file.write(decrypted)
