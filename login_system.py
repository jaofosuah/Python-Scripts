# Simple Login System

username = "Josey"
password = "login25"
attempts = 0

while attempts < 3:
    user = input("Username: ")
    pwd = input("Password: ")
    attempts += 1
    
    if user == username and pwd == password:
        print("Access granted!")
        break
    elif attempts < 3:
        print(f"Access denied! {3 - attempts} try(ies) left.")
    else:
        print("Account locked!")
