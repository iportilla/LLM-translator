"""Tests for the Streamlit page, using Streamlit's AppTest and a mocked translate()."""

import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


class AppTests(unittest.TestCase):
    def run_app(self):
        app = AppTest.from_file("app.py", default_timeout=30)
        app.run()
        return app

    def test_translation_is_shown(self):
        with patch("Translator.translate", return_value="Hola") as translate:
            app = self.run_app()
            app.text_area[0].input("Hello")
            app.button[0].click().run()

        self.assertEqual(app.code[0].value, "Hola")
        kwargs = translate.call_args.kwargs
        self.assertEqual(kwargs["text"], "Hello")
        self.assertEqual(kwargs["target_language"], "Spanish")
        self.assertEqual(kwargs["source_language"], "auto-detected language")
        self.assertEqual(kwargs["api_base"], "http://127.0.0.1:11434/v1")

    def test_error_is_reported(self):
        with patch("Translator.translate", side_effect=RuntimeError("unavailable")):
            app = self.run_app()
            app.text_area[0].input("Hello")
            app.button[0].click().run()

        self.assertIn("unavailable", app.error[0].value)

    def test_blank_text_is_rejected(self):
        with patch("Translator.translate") as translate:
            app = self.run_app()
            app.button[0].click().run()

        translate.assert_not_called()
        self.assertIn("Enter some text", app.error[0].value)


if __name__ == "__main__":
    unittest.main()
