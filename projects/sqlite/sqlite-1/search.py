import sqlite3

conex = sqlite3.connect("meu-db.db")
cursor = conex.cursor()

id_search = 1

sql = "SELECT nome, email FROM user WHERE id = ?"
cursor.execute(sql,(id_search,))

utilizador = cursor.fetchone()

conex.close()


if utilizador:
	print(f"User: {utilizador[0]}, {utilizador[1]}")
else:
	print("Reqisicao nao existente")
