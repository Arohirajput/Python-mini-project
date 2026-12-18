password = input("Enter your password:")

if len(password) < 6:
    print("Weak Password")

elif (len(password) >=8 and 
     any(char.isdigit() for char in password) and 
     any(char.issupper()for char in password) and
     any(char.islower() for char in password)):
     print("Strong Password")

else:
    print("Medium Password")