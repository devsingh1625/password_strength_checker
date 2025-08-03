password = input("Please type a password (Must be 8 characters):  ")

has_length = False
has_upperCase = False
has_number = False
has_symbol = False

if len(password) >= 8:
    print("That  length works! ")
    has_length = True
else:
    print("That password is too short, try again")


for x in password:
    if x.isupper() == True:
        print("✅ Has uppercase letter")
        has_upperCase = True
        break

if x.isupper() == False:
    print("❌ Must include at least one uppercase letter")


for x in password:
    if x.isdigit() == True:
        print("# has a number")
        has_number = True
        break
if x.isdigit() == False:
    print("❌ Must include at least one number")


symbols = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\"

for x in password:
    if x in symbols:
        print("You have an allowed symbol")
        has_symbol = True
        break
if x not in symbols:
    print("You do not have an allowed symbol")


if has_length == True and has_upperCase == True and has_number == True and has_symbol == True:
    print("Password Strength: Strong ✅ ")
else:
    print("Password Strength: ❌ Weak  ")
    print("Try Again!")
