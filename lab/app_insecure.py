"""Exemplo didático: consulta SQL montada por concatenação.

Não execute contra serviços de terceiros. Use apenas para revisão local.
"""

def find_user(connection, username):
    query = "SELECT id, username FROM users WHERE username = '" + username + "'"
    return connection.execute(query).fetchone()
