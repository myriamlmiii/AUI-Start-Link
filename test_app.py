"""UI tests with the hosted provider disconnected."""
import os
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


class AppTests(unittest.TestCase):
    @patch.dict(os.environ, {"AUI_MODE": "demo"})
    def test_local_directory_and_filter(self):
        app = AppTest.from_file("app.py").run(timeout=20)
        self.assertFalse(app.exception)
        self.assertEqual(len(app.dataframe[0].value), 3)
        app.selectbox[0].select("Education").run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.dataframe[0].value), 1)
        self.assertFalse(app.text_input)

    @patch.dict(os.environ, {"AUI_MODE": "demo"})
    def test_invalid_range(self):
        app = AppTest.from_file("app.py").run(timeout=20)
        app.number_input[0].set_value(2000)
        app.number_input[1].set_value(1000)
        app.run()
        self.assertFalse(app.exception)
        self.assertTrue(app.warning)
        self.assertFalse(app.dataframe)

    @patch.dict(os.environ, {"AUI_MODE": "connected", "SUPABASE_URL": "",
                             "SUPABASE_PUBLISHABLE_KEY": ""})
    def test_missing_configuration(self):
        app = AppTest.from_file("app.py").run(timeout=20)
        self.assertFalse(app.exception)
        self.assertTrue(app.error)
        self.assertFalse(app.dataframe)
        self.assertFalse(app.text_input)
