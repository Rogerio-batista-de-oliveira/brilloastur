import os
import unittest

os.environ["SECRET_KEY"] = "test-only-secret"
os.environ["ADMIN_USER"] = "test-admin"
os.environ["ADMIN_PASS"] = "test-password"
os.environ["SESSION_COOKIE_SECURE"] = "0"

from app import app


class SecurityTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_delete_get_rejected(self):
        self.assertEqual(self.client.get("/eliminar_presupuesto/1").status_code, 405)

    def test_logout_get_rejected(self):
        self.assertEqual(self.client.get("/logout").status_code, 405)

    def test_login_without_csrf_rejected(self):
        self.assertEqual(self.client.post("/login", data={"username": "test-admin", "password": "test-password"}).status_code, 400)

    def test_admin_requires_login(self):
        self.assertEqual(self.client.get("/admin").status_code, 302)

    def test_valid_login(self):
        with self.client.session_transaction() as session:
            session["csrf_token"] = "test-token"
        response = self.client.post("/login", data={"username": "test-admin", "password": "test-password", "csrf_token": "test-token"})
        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as session:
            self.assertTrue(session["logged_in"])

    def test_invalid_status_rejected(self):
        with self.client.session_transaction() as session:
            session["logged_in"] = True
            session["csrf_token"] = "test-token"
        response = self.client.post("/actualizar_estatus/1", data={"estatus": "invalid", "csrf_token": "test-token"})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
