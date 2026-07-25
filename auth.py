from logger import log_info, log_warning

VALID_CREDENTIALS = {
    "admin": "admin123"
}

def login():
    print("Librarian Login")
    username = input("Username: ")
    password = input("Password: ")

    if username in VALID_CREDENTIALS and VALID_CREDENTIALS[username] == password:
        print("Login Successful! /n")
        log_info(f"User '{username}' logged in successfully.")
        return True
    else:
        print("Invalid Username or password. /n")
        log_warning(f"Failder login attempt for username'{username}'.")
        return False
    

