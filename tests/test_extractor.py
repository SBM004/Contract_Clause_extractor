"""
Unit tests for PDF extractor utility.
"""

import unittest
from unittest.mock import patch, MagicMock
from src.utils.extractor import extractor


class TestExtractor(unittest.TestCase):
    """Unit tests for extractor functions."""

    @patch('src.utils.extractor.fitz')
    @patch('src.utils.extractor.estimate_token')
    @patch('src.utils.extractor.answer')
    def test_extractor_success(self, mock_answer, mock_estimate, mock_fitz):
        """Test successful PDF extraction."""
        # Mock PDF content
        mock_doc = MagicMock()
        mock_page = MagicMock()
        mock_page.get_text.return_value = "Sample contract text"
        mock_doc.__iter__.return_value = [mock_page]
        mock_fitz.open.return_value.__enter__.return_value = mock_doc

        # Mock token estimation and LLM response
        mock_estimate.return_value = 1000
        mock_answer.return_value = {"contract_type": "NDA", "clauses": []}

        # Create mock file
        mock_file = MagicMock()
        mock_file.read.return_value = b"fake pdf content"

        result = extractor(mock_file, "test-id")

        self.assertIsInstance(result, dict)
        self.assertEqual(result["contract_type"], "NDA")
        mock_fitz.open.assert_called_once()
        mock_estimate.assert_called_once()
        mock_answer.assert_called_once()

    @patch('src.utils.extractor.fitz')
    @patch('src.utils.extractor.estimate_token')
    def test_extractor_too_large_pdf(self, mock_estimate, mock_fitz):
        """Test extraction failure for too large PDF."""
        mock_estimate.return_value = 150000  # Over limit

        mock_file = MagicMock()

        with self.assertRaises(RuntimeError) as context:
            extractor(mock_file, "test-id")

        self.assertIn("too large", str(context.exception))

    @patch('src.utils.extractor.fitz')
    @patch('src.utils.extractor.estimate_token')
    @patch('src.utils.extractor.answer')
    def test_extractor_processing_error(self, mock_answer, mock_estimate, mock_fitz):
        """Test extraction with processing error."""
        # Mock PDF content
        mock_doc = MagicMock()
        mock_page = MagicMock()
        mock_page.get_text.return_value = "Sample text"
        mock_doc.__iter__.return_value = [mock_page]
        mock_fitz.open.return_value.__enter__.return_value = mock_doc

        mock_estimate.return_value = 1000
        mock_answer.side_effect = Exception("LLM error")

        mock_file = MagicMock()
        mock_file.read.return_value = b"content"

        with self.assertRaises(RuntimeError) as context:
            extractor(mock_file, "test-id")

        self.assertIn("Extractor failed", str(context.exception))


if __name__ == '__main__':
    unittest.main()
