#Login 

from getpass import getpass
users={}
while True:
	print("1)Sign up:")
	print("2)Sign in:")
	print("3)Exit:")
	ch=input("Choose:")
	if ch=="1":
		name=input("Enter the name:")
		email=input("Enter the mail id:")
		number=int(input("Enter the number:"))
		password=getpass("Enter the password:")
		users[name]={"Email":email,"Number":number,"Password":password}
		print("User saved!")
		
	if ch=="2":
		email=input("Enter the mail id:")
		if email in users[name]["Email"]:
			password=getpass("Enter the pasword:")
			if password==users[name]["Password"]:
				print("Signed up!!")
			else:
				print("Wrong password!")
		else:
			print("Wrong email or email doesnt exist!")
			print("Please Choose sign in!")
	
	if ch=="3":
		print("Thank you!")
		break
