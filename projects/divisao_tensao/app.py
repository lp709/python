volt = float(input("Volt: "))

r1 = input("R1: ")
r2 = input("R2: ")

r1 = float(r1)
r2 = float(r2)

calculo = r2 / (r1 + r2) * volt
print(f"A sua divisao de tensao e: {calculo:.2f}")