# asking user to enter password
password = input("Enter your password: ")

# nested if-else statement: checking whether the password is strong or not
if len(password) >= 8:  # checking the length of the password
  # outer if block
  if any(char.isdigit() for char in password): # checking if the password consists of any numeral value
    # inner if block
    print("Password is strong.")
  else:
    # inner else block
    print("Password must contain at least one number.")
else:
  # outer else block
  print("Password is too short. It must be at least 8 characters long.")
