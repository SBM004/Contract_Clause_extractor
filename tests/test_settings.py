"""
Unit tests for settings configuration.
"""

import unittest
from unittest.mock import patch
from src.config.settings import Settings, validate_settings


class TestSettings(unittest.TestCase):
    """Unit tests for settings module."""

    @patch.dict('os.environ', {
        'SECRET_KEY': 'test-secret',
        'GOOGLE_API_KEY': 'test-google-key',
        'OPENAI_API_KEY': 'test-openai-key',
        'DB_NAME': 'test_db',
        'DB_USER': 'test_user',
        'DB_PASSWORD': 'test_pass',
        'DB_HOST': 'localhost',
        'OPENSEARCH_HOST': 'localhost',
    })
    def test_settings_initialization(self):
        """Test settings initialization with environment variables."""
        settings = Settings()

        self.assertEqual(settings.SECRET_KEY, 'test-secret')
        self.assertEqual(settings.GOOGLE_API_KEY, 'test-google-key')
        self.assertEqual(settings.OPENAI_API_KEY, 'test-openai-key')
        self.assertEqual(settings.DB_NAME, 'test_db')
        self.assertEqual(settings.DB_USER, 'test_user')
        self.assertEqual(settings.DB_PASSWORD, 'test_pass')
        self.assertEqual(settings.OPENSEARCH_HOST, 'localhost')

    @patch.dict('os.environ', {
        'SECRET_KEY': 'test-secret',
        'GOOGLE_API_KEY': '',
        'OPENAI_API_KEY': 'test-openai-key',
    })
    def test_validate_settings_missing_key(self):
        """Test validation fails with missing required settings."""
        settings = Settings()
        with self.assertRaises(ValueError) as context:
            validate_settings(settings)

        self.assertIn('GOOGLE_API_KEY', str(context.exception))

    @patch.dict('os.environ', {
        'SECRET_KEY': 'test-secret',
        'GOOGLE_API_KEY': 'test-google-key',
        'OPENAI_API_KEY': 'test-openai-key',
    })
    def test_validate_settings_success(self):
        """Test validation succeeds with all required settings."""
        settings = Settings()
        # Should not raise
        validate_settings(settings)


if __name__ == '__main__':
    unittest.main()
