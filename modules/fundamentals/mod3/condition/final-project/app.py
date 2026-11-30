print(30 * "=")
print("Systema De Emprestimo")
print(30 * "=")

while True:
    #Nome e Idade
    data_name = input("\nDigite o seu primeiro e ultimo nome: ").title()
    data_idade = int(input("\nQual e a sua idade: "))
    if data_idade >= 18 and data_idade <= 30:
        print(f"\nOla, {data_name}, Parabens voce passou do requisito da idade\n")
    else:
        print(f"\nOla, {data_name}, Infelizmente voce nao passou no requisito da idade\n")
        break
    
    #Salario  
    data_salario = float(input("Qual e o seu salario liquido: "))
    if data_salario >= 899.99 and data_salario <= 1999.99:
        print(f"\nParabens {data_name}, voce passou do requisito do salario\n")
    else:
        print(f"\n{data_name} Infelizmente voce nao passou no requisito do salario\n")
        break
        
    #Quantidade de filhos  
    data_filhos = int(input("Tem quantos filhos, porfavor responda so com numeros: "))
    if data_filhos >= 0 and data_filhos <= 3:
        print(f"\n{data_name} parabens, voce passou do requisito final\n")
    else:
        print(f"\n{data_name} infelizmente voce nao passou do requisito final\n")
        break
    
    #Random 
    data_pergunta = input("Voce esta feliz?: ").lower()
    if data_pergunta == "sim":
        print(f"\n{data_name} parabens, voce passou em todos os requisitos\nIdade: {data_idade} | Salario: {data_salario} | Filhos: {data_filhos}")
        print(f"Ganhaste 500 euros\nAgora tens {data_salario + 500}\n")
        break
    elif data_pergunta == "nao":
        print("Saindo...")
        break
    else:
        print("Tente Novamente")

print(30 * "=")
print("Final do Programa")
print(30 * "=")
