"""
app.py

Aplicação de laboratório, INTENCIONALMENTE vulnerável, criada apenas para
testar a skill `vulnerability-analysis` do DIO Agent (análise de AppSec).

Não possui conexão com a internet, não expõe nenhuma porta de rede e não
deve ser usada como referência de código seguro. Ela existe só para o
agente analisar e você, estudante, aprender a identificar e corrigir a
falha com o apoio dele.
"""

import sqlite3

DB = "usuarios_teste.db"


def preparar_banco_de_teste():
    """Cria um banco de dados SQLite local, só para este teste de laboratório."""
    conexao = sqlite3.connect(DB)
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT, senha TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("admin", "senha_super_secreta"),
    )
    conexao.commit()
    conexao.close()


def login(usuario_digitado: str, senha_digitada: str) -> bool:
    """
    ⚠️ VULNERÁVEL DE PROPÓSITO: monta a consulta SQL concatenando
    diretamente o que a pessoa digitou, sem nenhuma validação ou
    parametrização. Isso é um SQL Injection clássico.
    """
    conexao = sqlite3.connect(DB)
    cursor = conexao.cursor()

    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario_digitado
        + "' AND senha = '"
        + senha_digitada
        + "'"
    )
    print(f"[DEBUG] Consulta executada: {consulta}")

    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()

    return resultado is not None


if __name__ == "__main__":
    preparar_banco_de_teste()

    print("=== Login de teste (ambiente de laboratório) ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("Login bem-sucedido!")
    else:
        print("Usuário ou senha incorretos.")
