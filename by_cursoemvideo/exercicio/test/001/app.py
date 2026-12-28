#Eu vou tentar replicar o exercicio ex008, com POO
#POO = Programacao Orientada a Objeto

class Soma:
	def __init__(number, valor1=0, valor2=0):
		number.valor1 = int(valor1)
		number.valor2 = int(valor2)

	def calculo(number):
		return number.valor1 + number.valor2

s = Soma()

s.valor1 = int(input("Digite um numero: "))
s.valor2 = int(input("Digite outro numero: "))

print(f"A soma entre {s.valor1} e {s.valor2}: {s.calculo()}")
