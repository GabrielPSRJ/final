import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"

ALGORITMO = "pbkdf2_sha256"
ITERACOES = 600_000
TAMANHO_CHAVE = 32


def hash_senha(senha, sal=None):
    sal = sal or os.urandom(16)
    chave = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES, dklen=TAMANHO_CHAVE
    )
    return f"{ALGORITMO}${ITERACOES}${sal.hex()}${chave.hex()}"


def verificar_senha(senha, gravado):
    try:
        algoritmo, iteracoes, sal_hex, chave_hex = gravado.split("$")
        if algoritmo != ALGORITMO:
            return False
        sal = bytes.fromhex(sal_hex)
        esperado = bytes.fromhex(chave_hex)
        calculada = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            sal,
            int(iteracoes),
            dklen=len(esperado),
        )
        return hmac.compare_digest(calculada, esperado)
    except (AttributeError, ValueError):
        return False


def fazer_login(usuario, senha, caminho_bd=None):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or len(usuario) > 150 or len(senha) > 1024:
        return "Acesso Negado."

    caminho = caminho_bd or DB_PATH
    with closing(sqlite3.connect(caminho)) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()

    if linha is None:
        return "Acesso Negado."

    if verificar_senha(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."