import sqlite3

conexao = sqlite3.connect("sistema.db")

cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome TEXT NOT NULL,
               telefone TEXT,
               email TEXT UNIQUE,
               serie TEXT,
               curso TEXT,
               turno TEXT,
               senha TEXT NOT NULL
)
""")

conexao.commit()

conexao.close()

