import os
import unittest

from app.config import load_environment


class LangSmithConfigTests(unittest.TestCase):
    def setUp(self):
        for key in [
            "LANGSMITH_TRACING",
            "LANGCHAIN_TRACING_V2",
            "LANGSMITH_API_KEY",
            "LANGCHAIN_API_KEY",
            "LANGSMITH_PROJECT",
            "LANGCHAIN_PROJECT",
            "LANGSMITH_ENDPOINT",
            "LANGCHAIN_ENDPOINT",
        ]:
            os.environ.pop(key, None)

    def test_load_environment_sets_langsmith_vars(self):
        load_environment()

        self.assertEqual(os.environ["LANGSMITH_TRACING"], "true")
        self.assertEqual(os.environ["LANGCHAIN_TRACING_V2"], "true")
        self.assertEqual(os.environ["LANGSMITH_API_KEY"], os.environ["LANGCHAIN_API_KEY"])
        self.assertEqual(os.environ["LANGSMITH_PROJECT"], os.environ["LANGCHAIN_PROJECT"])
        self.assertEqual(os.environ["LANGSMITH_ENDPOINT"], os.environ["LANGCHAIN_ENDPOINT"])


if __name__ == "__main__":
    unittest.main()
