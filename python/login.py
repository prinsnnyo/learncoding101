email = []
password = []
confirm_pass = []
print("\n-----Register your account !!!-----\n")

email = input("Enter your email: ")
password = input("Enter your password: ")

print("\n-----Confirm your password !!-----\n")
confirm_pass =  input("Confirm pass here: ")

while True:
    if confirm_pass != password:  
        print("Password is Incorrect!\n")
    break

print("\n-----Login Form-----\n")
user_email = input("Enter your email: ")
user_pass = input("Enter your password: ")
if user_email == email and user_pass == password:
    print("Login sucessfully!")
else:
    print("Invalid email or password please try again !")

