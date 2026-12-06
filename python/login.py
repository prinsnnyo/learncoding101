email = []
password = []
confirm_pass = []
print("\n-----Register your account !!!-----\n")

email = input("Enter your email: ")
password = input("Enter your password: ")

print("Confirm your password!!\n")
confirm_pass =  input("Confirm pass here: ")


while True:
    if confirm_pass != password:  
        print("Password is Incorrect!")
        break


