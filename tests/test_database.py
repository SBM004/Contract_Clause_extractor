"""
Unit tests for database operations.
"""

import unittest
from unittest.mock import patch, MagicMock
from src.database import store_database


class TestDatabase(unittest.TestCase):
    """Unit tests for database functions."""

    @patch('src.database.conn')
    @patch('src.database.init_db')
    def test_store_database_success(self, mock_init, mock_conn):
        """Test successful database storage."""
        # Mock connection and cursor
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor

        # Test data
        json_file = {
            "contract_type": "NDA",
            "clauses": [
                {"clause_heading": "Confidentiality", "clause": "Keep secrets"},
                {"clause_heading": "Term", "clause": "1 year"}
            ]
        }
        contract_id = "test-123"
        file_name = "test.pdf"

        result = store_database(json_file, contract_id, file_name)

        # Verify contract insertion
        self.assertEqual(mock_cursor.execute.call_count, 3)  # 1 contract + 2 clauses
        self.assertEqual(mock_conn.commit.call_count, 2)  # After contract and clauses
        self.assertEqual(result, json_file)
        mock_cursor.close.assert_called_once()

    @patch('src.database.conn')
    @patch('src.database.init_db')
    def test_store_database_error(self, mock_init, mock_conn):
        """Test database storage with error."""
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.execute.side_effect = Exception("DB error")

        json_file = {"contract_type": "NDA", "clauses": []}

        with self.assertRaises(RuntimeError) as context:
            store_database(json_file, "test-id", "test.pdf")

        self.assertIn("Database operation failed", str(context.exception))
        mock_cursor.close.assert_called_once()


if __name__ == '__main__':
    unittest.main()
