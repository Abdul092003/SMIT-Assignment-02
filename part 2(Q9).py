correct_password = "Karachi123"
check = False

while not check:
    password = input("Enter your password: ")
    if password == correct_password:
        print(f"Your password '{password}' is correct")
        check = True
    else:
        print("Incorrect password. Try again.")
