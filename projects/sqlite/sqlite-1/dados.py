import sqlite3 

conex = sqlite3.connect("meu-db.db")
cursor = conex.cursor()

nome = input("Nome: ")
email = input("Email: ")

sql = "INSERT INTO user (nome, email) VALUES (?,?)"

try:
	cursor.execute(sql,(nome,email))
	conex.commit()
	print("Done")


except sqlite3.IntegrityError:
	print("Erro: user ja adicionado")

except Exception as e:
	print(f"Ouve um erro: {e}")

conex.close()
