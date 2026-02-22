##   Code a system that allows a user 5 login attempts:
	##	If the user enters empty input, skip that attempt (continue)
	##	If the user enters the correct password, stop immediately (break)
	##	Otherwise, allow the next attempt
password="nishan123"
for i in range(1,6):
    paswrd=input("enter the password")
    if paswrd =="":
        print("invalid ")
        continue
    elif paswrd==password:
        print("login successful")
        break
    else:
        print("wrong password")
    
