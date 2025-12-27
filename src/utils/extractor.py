"""
PDF text extraction utilities.
"""

import logging
from ..services.llm import answer
from .tiktoken import estimate_token
from ..config import settings
import fitz

logger = logging.getLogger(__name__)


def extractor(file, file_id: str) -> dict:
    """
    Extract text from PDF file and process clauses using LLM.

    Args:
        file: Flask file object from upload
        file_id: Unique identifier for the contract

    Returns:
        dict: Processed contract data with clauses

    Raises:
        RuntimeError: If extraction or processing fails
    """
    try:
        logger.info(f"Starting PDF extraction for file_id: {file_id}")
        text = ""
        pdf_bytes = file.read()

        with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text("text")

        token_length = estimate_token(text)
        logger.debug(f"Estimated token length: {token_length}")

        if token_length > settings.MAX_TOKEN_LENGTH:
            logger.warning(f"PDF too large: {token_length} tokens > {settings.MAX_TOKEN_LENGTH}")
            return {"error": f"PDF is too large (max {settings.MAX_TOKEN_LENGTH} tokens)"}

        response = answer(text, file_id, token_length)
        logger.info(f"Successfully extracted clauses for file_id: {file_id}")
        return response

    except Exception as e:
        logger.error(f"Extractor failed for file_id {file_id}: {str(e)}")
        raise RuntimeError(f"Extractor failed: {str(e)}")
