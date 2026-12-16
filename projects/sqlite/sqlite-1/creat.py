import sqlite3

conex = sqlite3.connect("meu-db.db")

cursor = conex.cursor()


comando = """
CREATE TABLE IF NOT EXISTS user(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome TEXT NOT NULL,
	email TEXT UNIQUE NOT NULL
)
"""
cursor.execute(comando)

conex.commit()
conex.close()

print("Banco De Dados Criado Com Sucesso")
