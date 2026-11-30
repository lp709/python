import random

while True:
	option = ["pedra", "papel", "tesoura"]
	choice = random.choice(option)

	data = input("Type here: ").lower()

	if data != choice:
		print("You lost")
	else:
		print("You Win")
		break
