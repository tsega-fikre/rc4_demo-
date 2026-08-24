my_key = "MySecretKey123"

def decrypt_file():
    f = open("file.txt", "rb")
    data = f.read()
    f.close()
    
    print("Reading encrypted file...")
    print("Size:", len(data))
    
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
    
    decrypted_data = bytearray()
    for n in range(len(data)):
        decrypted_data.append(data[n] ^ keystream[n])
    
    out = open("file.txt", "wb")
    out.write(decrypted_data)
    out.close()
    
    print("Decryption finished!")

print("Starting decryption...")
decrypt_file()
print("File restored!")
