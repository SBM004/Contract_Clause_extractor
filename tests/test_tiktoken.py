import unittest
from src.utils.tiktoken import estimate_token


class TestTiktoken(unittest.TestCase):
    """Unit tests for tiktoken utility functions."""

    def test_estimate_token(self):
        """Test token estimation for a simple string."""
        text = "Hello world"
        tokens = estimate_token(text)
        self.assertIsInstance(tokens, int)
        self.assertGreater(tokens, 0)

    def test_estimate_token_empty(self):
        """Test token estimation for empty string."""
        text = ""
        tokens = estimate_token(text)
        self.assertEqual(tokens, 0)


if __name__ == '__main__':
    unittest.main()
