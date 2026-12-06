rain = input("Esta a chover?\nS ou N: ").lower()

if rain == "s" or rain == "sim":
        print("Eu recomendo nao sair de casa")
elif rain == "n" or rain == "nao":
    print("Pode sair de casa avontade")
else:
    print("saindo...")