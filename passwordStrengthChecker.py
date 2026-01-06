num=False; up=0; low=0; splChar=0; count=0

special_characters = ['*', '@', '$', '%', '_', ':', '.', '/', '^', '~', '>', '#', '(', ')', '<', '!', '&','-','+','=','?']

pwd=input("Enter your password: ")

if len(pwd)<8:
    print("Password must contain at least 8 characters")
else:
    for p in pwd:
        if p.isnumeric():
            num=1
        if p.isupper():
            up=1
        if p.islower():
            low=1
        if p in special_characters:
            splChar=1

    if num:
        count += 1
    if up:
        count += 1
    if low:
        count += 1
    if splChar:
        count += 1

    if not num or not up or not low or not splChar:
        if count<=2:
            print("Password strength: Weak")
        elif count==3:
            print("Password strength: Medium")

        print("It should contain the following:")

        if not num:
            print("A number")
        if not up and not low:
            print("An alphabet")
        else:
            if not up:
                print("An uppercase letter")
            if not low:
                print("A lowercase letter")
        if not splChar:
            print("A special character")
    else:
        print("Password strength: Strong")