def check_file():
    try:
        f = open("file.txt", "r")
        content = f.read()
        f.close()
        
        print("Here's what's in file.txt:")
        print("========================================")
        print(content)
        print("========================================")
        
        lines = content.split("\n")
        print("Number of lines:", len(lines))
        
        print("Number of characters:", len(content))
        
        if "Hello World" in content:
            print("✅ Found 'Hello World' - file looks good!")
        else:
            print("❌ Hmm... file doesn't have 'Hello World'")
            
        if "secret" in content:
            print("✅ Found 'secret' in the file")
        
    except:
        print("Oops! Couldn't read the file!")

print("Checking file.txt...")
check_file()
print("Done checking!")
