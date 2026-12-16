import os
import unittest
from unittest.mock import Mock, patch

import keyword_enhancer


class KeywordEnhancerConfigTests(unittest.TestCase):
    def test_client_is_created_after_key_is_available(self):
        fake_client = Mock()
        fake_client.chat.completions.create.return_value.choices = [
            Mock(message=Mock(content="Python, RAG"))
        ]
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}), patch(
            "keyword_enhancer.OpenAI", return_value=fake_client
        ) as openai_factory:
            result = keyword_enhancer.suggest_keywords("Python developer", [{"description": "RAG"}])
        openai_factory.assert_called_once_with(api_key="test-key")
        self.assertEqual(result, "Python, RAG")

    def test_missing_key_fails_with_actionable_message(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "OPENAI_API_KEY"):
                keyword_enhancer.suggest_keywords("resume", [])


if __name__ == "__main__":
    unittest.main()
