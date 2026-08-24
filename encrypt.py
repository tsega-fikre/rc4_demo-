import os
my_key = "MySecretKey123"

def encrypt_file():
    file = open("file.txt", "rb")
    data = file.read()
    file.close()
    
    print("File size is: " + str(len(data)))
    print("First few bytes:", data[:20])
    
    key_bytes = []
    for c in my_key:
        key_bytes.append(ord(c))
    
    S = []
    for i in range(256):
        S.append(i)
    
    j = 0
    for i in range(256):
        j = (j + S[i] + key_bytes[i % len(key_bytes)]) % 256
        temp = S[i]
        S[i] = S[j]
        S[j] = temp
    
    i = 0
    j = 0
    keystream = []
    
    for counter in range(len(data)):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        
        temp = S[i]
        S[i] = S[j]
        S[j] = temp
        
        k = S[(S[i] + S[j]) % 256]
        keystream.append(k)
    
    encrypted_data = bytearray()
    for n in range(len(data)):
        encrypted_data.append(data[n] ^ keystream[n])
    
    outfile = open("file.txt", "wb")
    outfile.write(encrypted_data)
    outfile.close()
    
    print("Done encrypting!")

print("Starting encryption...")
encrypt_file()
print("File has been encrypted!")
