
import sqlite3
import hashlib
import os
import hmac

DATABASE = "laboratorio_seguro.db"


def conectar():
    return sqlite3.connect(DATABASE)


def gerar_hash(senha, salt=None):
    if salt is None:
        salt = os.urandom(16)

    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        600_000
    )

    return salt, senha_hash


def verificar_senha(senha, salt, hash_original):
    _, hash_tentativa = gerar_hash(senha, salt)

    return hmac.compare_digest(
        hash_tentativa,
        hash_original
    )


def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
    """)

    cursor.execute(
        "SELECT id FROM usuarios WHERE username = ?",
        ("admin",)
    )

    if cursor.fetchone() is None:
        salt, senha_hash = gerar_hash("senha123")

        cursor.execute(
            """
            INSERT INTO usuarios (username, salt, password_hash)
            VALUES (?, ?, ?)
            """,
            ("admin", salt, senha_hash)
        )

    conexao.commit()
    conexao.close()


def login(username, password):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # CONSULTA PARAMETRIZADA: proteção contra SQL Injection
        cursor.execute(
            """
            SELECT salt, password_hash
            FROM usuarios
            WHERE username = ?
            """,
            (username,)
        )

        resultado = cursor.fetchone()

        if resultado is None:
            return False

        salt, hash_original = resultado

        return verificar_senha(
            password,
            salt,
            hash_original
        )

    finally:
        conexao.close()


if __name__ == "__main__":
    criar_banco()

    print("=" * 45)
    print("       GUARDAI SECURITY - LOGIN SEGURO")
    print("=" * 45)

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("\n[+] Acesso autorizado!")
    else:
        print("\n[-] Acesso negado!")

    print("\nVerificação de segurança concluída.")
          
