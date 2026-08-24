
def create_file():
    print("Creating test file for my RC4 encryption project...")
    
    content = """Hello World! my name is tsegazeab fikre
i am 4th year sodtware Egninerin student at Jimma universty
I love cyber sec speacialy offensive secuty
i also loved relay much my summer camp experi"""
    
    f = open("file.txt", "w")
    f.write(content)
    f.close()
    
    print("File created successfully!")
    print("Original content:")
    print("--------------------------------")
    print(content)
    print("--------------------------------")
    
    words = content.split()
    print("Number of words:", len(words))
    print("Number of characters:", len(content))

create_file()
