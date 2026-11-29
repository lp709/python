import random

while True:
	opcao = ["rock", "paper", "scissor"]

	escolha = random.choice(opcao)

	data = input("rock, paper or scissor: ")

	if escolha == data:
		print(f"You win, {escolha}")
		break
	else:
		print(f"You lost, {escolha}")
