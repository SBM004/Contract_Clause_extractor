"""
Database operations for storing contracts and clauses.
"""

import logging
import uuid
from .utils.connection import conn
from .init_db import init_db
from .config import settings

logger = logging.getLogger(__name__)

# Initialize database on import
init_db()


def store_database(json_file: dict, contract_id: str, file_name: str) -> dict:
    """
    Store contract and clause data in the database.

    Args:
        json_file: Processed contract data with clauses
        contract_id: Unique contract identifier
        file_name: Original PDF filename

    Returns:
        dict: The processed contract data

    Raises:
        RuntimeError: If database operation fails
    """
    cursor = None
    try:
        logger.info(f"Storing contract data for ID: {contract_id}")
        cursor = conn.cursor()

        user_id = settings.DEFAULT_USER_ID  # TODO: Implement proper user authentication

        # Insert contract
        cursor.execute("""
            INSERT INTO contracts (user_id, contract_id, contract_name, contract_type)
            VALUES (%s, %s, %s, %s)
        """, (
            user_id,
            contract_id,
            file_name,
            json_file.get("contract_type")
        ))
        conn.commit()
        logger.info(f"Inserted contract: {contract_id}")

        # Insert clauses
        for clause in json_file.get("clauses", []):
            clause_id = str(uuid.uuid4())
            clause["clause_id"] = clause_id
            cursor.execute("""
                INSERT INTO clauses (contract_id, clause_id, clause_heading, clause)
                VALUES (%s, %s, %s, %s)
            """, (
                contract_id,
                clause_id,
                clause["clause_heading"],
                clause["clause"]
            ))
        conn.commit()
        logger.info(f"Inserted {len(json_file.get('clauses', []))} clauses for contract: {contract_id}")

        return json_file

    except Exception as e:
        logger.error(f"Database error: {str(e)}")
        raise RuntimeError(f"Database operation failed: {str(e)}")
    finally:
        if cursor:
            cursor.close()
