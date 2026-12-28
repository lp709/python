import time

soma = 0

for numero in range(0, 10):
    if numero % 2 != 0 and numero % 3 == 0:
        print(numero)
        
        soma = soma + numero
        time.sleep(0.60)

print(soma)
