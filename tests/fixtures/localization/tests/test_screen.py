import unittest

from screen import render


class ScreenTests(unittest.TestCase):
    def test_rendered_text_in_each_locale(self):
        for locale, title, greeting in [
            ("en", "Home", "Welcome, Ada!"),
            ("es", "Inicio", "¡Te damos la bienvenida, Ada!"),
            ("pt", "Início", "Boas-vindas, Ada!"),
        ]:
            with self.subTest(locale=locale):
                html = render(locale, "Ada")
                self.assertIn(f'<main lang="{locale}">', html)
                self.assertIn(f"<h1>{title}</h1>", html)
                self.assertIn(f"<p>{greeting}</p>", html)
