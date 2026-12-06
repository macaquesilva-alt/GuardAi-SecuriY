
import unittest
import os

from app_secure import criar_banco, login, DATABASE


class TestGuardAISecurity(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        if os.path.exists(DATABASE):
            os.remove(DATABASE)

        criar_banco()

    def test_login_valido(self):
        self.assertTrue(login("admin", "senha123"))

    def test_senha_incorreta(self):
        self.assertFalse(login("admin", "senhaerrada"))

    def test_usuario_inexistente(self):
        self.assertFalse(login("usuario_fake", "123456"))

    def test_entrada_sql_manipulada(self):
        entrada = "' OR '1'='1"
        self.assertFalse(login(entrada, "qualquer_senha"))

    def test_usuario_com_sql_na_senha(self):
        senha = "' OR '1'='1' --"
        self.assertFalse(login("admin", senha))


if __name__ == "__main__":
    unittest.main(verbosity=2)
  python -m unittest -v test_security.py
