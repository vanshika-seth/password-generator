# Password Generator Program
# Simple student-style version

import random
import string

print("=== Password Generator ===")

while True:
    # show menu
    print("\nChoose an option:")
    print("1. Generate password")
    print("2. Exit")

    choice = input("Enter choice (1/2): ")

    if choice == "2":
        print("Goodbye!")
        break

    elif choice == "1":
        # ask for length
        length = int(input("Enter desired password length: "))

        # characters to use
        chars = string.ascii_letters + string.digits + string.punctuation

        # make password
        password = ""
        for i in range(length):
            password += random.choice(chars)

        print("Generated password:", password)

    else:
        print("Invalid choice, try again.")
