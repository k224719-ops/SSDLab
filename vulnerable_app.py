# vulnerable_app.py

# Another simple vulnerable app for GitHub testing

users = {
    "admin": "admin123",
    "user": "pass"
}

def login():
    print("Login Page")
    u = input("Username: ")
    p = input("Password: ")

    if u in users and users[u] == p:
        print("Welcome,", u)
    else:
        print("Access denied")

def read_file():
    name = input("Enter file name to read: ")
    try:
        f = open(name, "r")
        print(f.read())
        f.close()
    except:
        print("Error reading file")

def dangerous_exec():
    cmd = input("Enter Python code: ")
    exec(cmd)

def menu():
    while True:
        print("\n1.Login")
        print("2.Read File")
        print("3.Run Code")
        print("4.Exit")

        ch = input("Choice: ")

        if ch == "1":
            login()
        elif ch == "2":
            read_file()
        elif ch == "3":
            dangerous_exec()
        elif ch == "4":
            break
        else:
            print("Invalid")

menu()
