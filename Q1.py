name = input("Enter your username: ")

if name.strip() == "":
    print("Invalid username, it cannot be only spaces")
elif name.lower() == "admin":
    print("Invalid username, admin is not allowed")
elif len(name) < 5:
    print("Invalid username, it must have at least 5 characters")
else:
    print("Username is valid")
