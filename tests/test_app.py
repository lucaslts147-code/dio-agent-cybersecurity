import sqlite3
import unittest

from agent.app import cadastrar_usuario, criar_tabela, fazer_login


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        criar_tabela(self.db)
        cadastrar_usuario(self.db, "aluno", "senha-de-laboratorio")

    def tearDown(self):
        self.db.close()

    def test_senha_correta(self):
        self.assertTrue(fazer_login(self.db, "aluno", "senha-de-laboratorio"))

    def test_senha_incorreta(self):
        self.assertFalse(fazer_login(self.db, "aluno", "senha-errada"))

    def test_usuario_inexistente(self):
        self.assertFalse(fazer_login(self.db, "desconhecido", "qualquer-senha"))

    def test_entrada_com_caracteres_sql_nao_autentica(self):
        self.assertFalse(fazer_login(self.db, "aluno' --", "qualquer-senha"))


if __name__ == "__main__":
    unittest.main()
