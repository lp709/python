name = input("Your name: ").title()
age = int(input("Your age: "))
school = input("Your school: ").upper()

while True:
	online = input("Are you online: ").lower()

	if online == "yes":
		status = online.title()
		break
	elif online == "no":
		status = online.title()
		break

print(f"\nName: {name}\nAge: {age}\nSchool: {school}\nOnline: {status}")
