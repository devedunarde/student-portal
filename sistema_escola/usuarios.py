import sqlite3

def cadastrar_usuario(nome, telefone, email, serie, curso, turno, senha):

    conexao = sqlite3.connect("sistema.db")
    cursor = conexao.cursor()

    cursor.execute("""
INSERT INTO usuarios (nome, telefone, email, serie, curso, turno, senha)
                   """, (nome, telefone, email, serie, curso, turno, senha, ))
    
    conexao.commit()
    conexao.close()

def verificar_login(email, senha):

    conexao =  sqlite3.connect("sistema.db")
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT * FROM usuarios
                   WHERE email = ? AND senha = ?
                   """, (email, senha))
    
    usuario = cursor.fetchone()

    conexao.close()

    return usuario