
import sqlite3

def conectar():
    return sqlite3.connect("laboratorio.db")

def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute(
        "INSERT OR IGNORE INTO usuarios VALUES (1, 'admin', 'senha123')"
    )

    conexao.commit()
    conexao.close()

def login(username, password):
    conexao = conectar()
    cursor = conexao.cursor()

    # VULNERABILIDADE: SQL Injection
    consulta = (
        "SELECT * FROM usuarios WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )

    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()

    return resultado is not None

if __name__ == "__main__":
    criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("Acesso autorizado!")
    else:
        print("Acesso negado!")
      
