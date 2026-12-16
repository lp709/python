import sqlite3

conex = sqlite3.connect("meu-db.db")
cursor = conex.cursor()

cursor.execute("SELECT * FROM user")

user = cursor.fetchall()

print("Done")

for pessoas in user:
	print(f"ID: {user[0]} | User {user[1]} | Email: {user[2]}")
