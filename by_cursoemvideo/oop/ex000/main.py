#Declaracao de classe
class Gafanhoto:
	def __init__(self): #Metodo construtor

		#Atributo de instancia
		self.nome = ""
		self.idade = 0

	#Metodo de instancia
	def aniversario(self):
		self.idade = self.idade + 1 # ou self.idade += 1

	def mensagem(self):
		return f"{self.nome} e Gafanhoto(a), e tem {self.idade} anos de idade."


#Declaracao de objeto
g1 = Gafanhoto()
g1.nome = "Maria"
g1.idade = 17

g1.aniversario()
print(g1.mensagem())


g2 = Gafanhoto()
g2.nome = "Mauro"
g2.idade = 53

g2.aniversario()
print(g2.mensagem())

