import sqlite3
import time

conex = sqlite3.connect("meu-db.db")
cursor = conex.cursor()

cursor.execute("SELECT * FROM user")

users = cursor.fetchall()

print("Fetching...")
time.sleep(1.50)

for user in users:
	print(f"Id: {user[0]} | User: {user[1]} | Email: {user[2]}")
