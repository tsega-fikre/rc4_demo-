# run_manual.py
# i use this to test things manually

import os

def show_menu():
    print("\n" + "="*40)
    print("RC4 FILE ENCRYPTOR")
    print("1. Create test file")
    print("2. Encrypt file")
    print("3. Decrypt file")
    print("4. Check file")
    print("5. Show file content")
    print("6. Quit")
    print("="*40)
    
    choice = input("Enter choice: ")
    return choice

while True:
    choice = show_menu()
    
    if choice == "1":
        os.system("python3 make_test_file.py")
    elif choice == "2":
        os.system("python3 encrypt.py")
    elif choice == "3":
        os.system("python3 decrypt.py")
    elif choice == "4":
        os.system("python3 verify.py")
    elif choice == "5":
        os.system("cat file.txt")
    elif choice == "6":
        print("Goodbye!")
        break
    else:
       print("Invalid choice!")
