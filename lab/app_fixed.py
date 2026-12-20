"""Exemplo didático: consulta SQL parametrizada."""

def find_user(connection, username):
    query = "SELECT id, username FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchone()
