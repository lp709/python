class MyClass:
	def __init__(eu):
		eu.nome = "Leandro"
		eu.apelido = "Jesus"
		eu.idade = 17
		eu.escola = "Escola Segundaria fernão mendes pinto".title()
		eu.meu_aniversario()

	def meu_aniversario(eu):
		eu.data_aniversario = "17.11.2009"
		eu.aniversario = eu.idade + 1

	def mensagem(eu):
		return (
		f"Meu nome e {eu.nome}, eu tenho {eu.idade} de idade, em nasci em {eu.data_aniversario}, proximo ano eu "
	        f"farei {eu.aniversario} e estudo em {eu.escola}"
	)

aluno1 = MyClass()

print(aluno1.mensagem())


aluno2 = MyClass()
aluno2.nome = "Edvaldo"
aluno1.apelino = "Jesus"
aluno2.idade = 10
aluno2.aniversario = aluno2.idade + 1
aluno2.escola = "Escola Professor Rui Luis Gomes"
aluno2.data_aniversario = "02.10.2015"
print(aluno2.mensagem())
