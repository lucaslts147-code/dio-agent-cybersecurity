"""Exemplo defensivo de autenticação SQLite para estudo.

Usa consulta parametrizada e armazena somente hash PBKDF2 com salt.
Não reutilize credenciais reais em exercícios.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3

ITERATIONS = 200_000


def criar_tabela(conexao: sqlite3.Connection) -> None:
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            username TEXT PRIMARY KEY,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERATIONS
    )
    return salt, digest


def cadastrar_usuario(
    conexao: sqlite3.Connection, usuario: str, senha: str
) -> None:
    salt, digest = gerar_hash_senha(senha)
    conexao.execute(
        "INSERT INTO usuarios (username, salt, password_hash) VALUES (?, ?, ?)",
        (usuario, salt, digest),
    )


def fazer_login(
    conexao: sqlite3.Connection, usuario: str, senha: str
) -> bool:
    linha = conexao.execute(
        "SELECT salt, password_hash FROM usuarios WHERE username = ?",
        (usuario,),
    ).fetchone()
    if linha is None:
        return False
    salt, hash_armazenado = linha
    _, hash_informado = gerar_hash_senha(senha, salt)
    return hmac.compare_digest(hash_informado, hash_armazenado)
