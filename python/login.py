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

counter = 3
while counter>0:
    print("\n-----Login Form-----")
    user_email = input("Enter your email: ")
    user_pass = input("Enter your password: ")
    if user_email == email and user_pass == password:
        print("Login sucessfully!")
        break
    elif user_pass != password:
        counter -= 1
        print(f"Incorrect password: {counter} tries left")
if counter == 0:
    print("Out of attempts")

