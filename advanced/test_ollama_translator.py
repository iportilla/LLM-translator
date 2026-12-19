import io
import json
import sys
import unittest
from unittest.mock import patch

import OllamaTranslator
import Translator


class OllamaTranslatorTests(unittest.TestCase):
    def test_argument_text_uses_local_server(self):
        argv = ["OllamaTranslator.py", "--target", "Spanish", "Hello", "world"]
        with (
            patch.object(sys, "argv", argv),
            patch("OllamaTranslator.translate", return_value="Hola mundo") as translate,
            patch("sys.stdout", new_callable=io.StringIO) as stdout,
        ):
            self.assertEqual(OllamaTranslator.main(), 0)

        self.assertEqual(stdout.getvalue(), "Hola mundo\n")
        translate.assert_called_once_with(
            text="Hello world",
            source_language="auto-detected language",
            target_language="Spanish",
            api_key="ollama",
            model="qwen2.5:7b",
            api_base="http://127.0.0.1:11434/v1",
            timeout=300,
        )

    def test_stdin_and_selected_model(self):
        argv = [
            "OllamaTranslator.py", "--source", "Spanish", "--target", "English",
            "--model", "custom",
        ]
        with (
            patch.object(sys, "argv", argv),
            patch("sys.stdin", io.StringIO("Hola\n")),
            patch("OllamaTranslator.translate", return_value="Hello") as translate,
            patch("sys.stdout", new_callable=io.StringIO),
        ):
            self.assertEqual(OllamaTranslator.main(), 0)

        self.assertEqual(translate.call_args.kwargs["text"], "Hola\n")
        self.assertEqual(translate.call_args.kwargs["model"], "custom")
        self.assertEqual(translate.call_args.kwargs["source_language"], "Spanish")

    def test_api_failure_is_reported(self):
        argv = ["OllamaTranslator.py", "--target", "Spanish", "Hello"]
        with (
            patch.object(sys, "argv", argv),
            patch("OllamaTranslator.translate", side_effect=RuntimeError("unavailable")),
            patch("sys.stderr", new_callable=io.StringIO) as stderr,
        ):
            self.assertEqual(OllamaTranslator.main(), 1)

        self.assertIn("Translation failed: unavailable", stderr.getvalue())

    def test_blank_input_is_rejected(self):
        argv = ["OllamaTranslator.py", "--target", "Spanish"]
        with (
            patch.object(sys, "argv", argv),
            patch("sys.stdin", io.StringIO(" \n")),
            patch("sys.stderr", new_callable=io.StringIO),
            self.assertRaises(SystemExit) as exit_error,
        ):
            OllamaTranslator.main()

        self.assertEqual(exit_error.exception.code, 2)


class TranslationTimeoutTests(unittest.TestCase):
    def test_request_timeout_is_configurable_and_preserves_default(self):
        response_data = {"choices": [{"message": {"content": "Hola"}}]}
        with patch("Translator.urlopen") as urlopen:
            urlopen.return_value.__enter__.return_value.read.return_value = json.dumps(
                response_data
            ).encode()
            args = ("Hello", "English", "Spanish", "key", "model", "http://localhost/v1")
            self.assertEqual(Translator.translate(*args), "Hola")
            self.assertEqual(urlopen.call_args.kwargs["timeout"], 60)
            self.assertEqual(Translator.translate(*args, timeout=300), "Hola")
            self.assertEqual(urlopen.call_args.kwargs["timeout"], 300)

    def test_timeout_has_clear_error(self):
        with (
            patch("Translator.urlopen", side_effect=TimeoutError),
            self.assertRaisesRegex(RuntimeError, "timed out"),
        ):
            Translator.translate("Hello", "English", "Spanish", "key", "model", "http://localhost/v1")


if __name__ == "__main__":
    unittest.main()
