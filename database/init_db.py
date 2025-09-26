import sqlite3

conn = sqlite3.connect("todos.db")

with open ("database/schema.sql", "r") as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

print("Banco de dados criado com sucesso!")
