"""
LLM services for contract clause extraction and search.
"""

import json
import logging
from google import genai
from openai import OpenAI
from ..utils.prompts import prompts
from ..utils.chunking import chunking
from .opensearch import search_clauses
from ..config import settings

logger = logging.getLogger(__name__)

# Initialize clients
client_gemini = genai.Client(api_key=settings.GOOGLE_API_KEY)
client_openai = OpenAI(api_key=settings.OPENAI_API_KEY)


def answer(pdf_text: str, contract_id: str, token_length: int) -> dict:
    """
    Extract contract clauses using LLM.

    Args:
        pdf_text: Extracted text from PDF
        contract_id: Unique contract identifier
        token_length: Estimated token count of the text

    Returns:
        dict: Structured contract data with clauses

    Raises:
        RuntimeError: If extraction fails
    """
    try:
        logger.info(f"Processing contract {contract_id} with {token_length} tokens")

        if token_length < 8018:
            # Process as single document
            prompt = prompts(pdf_text, contract_id)
            response = client_gemini.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt,
                config={
                    "max_output_tokens": 8018,
                    "temperature": 0.3,
                    "top_p": 0.9,
                    "top_k": 40
                }
            )
            raw_text = response.text.strip()
            json_file = _parse_llm_response(raw_text)
        else:
            # Process in chunks
            chunks = chunking(pdf_text)
            json_file = {"contract_type": None, "clauses": []}

            for chunk in chunks:
                prompt = prompts(chunk, contract_id)
                response = client_gemini.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                    config={
                        "max_output_tokens": 8018,
                        "temperature": 0.3,
                        "top_p": 0.9,
                        "top_k": 40
                    }
                )
                raw_text = response.text.strip()
                chunk_json = _parse_llm_response(raw_text)

                # Merge results
                if not json_file["contract_type"]:
                    json_file["contract_type"] = chunk_json.get("contract_type")
                json_file["clauses"].extend(chunk_json.get("clauses", []))

        logger.info(f"Successfully extracted data for contract {contract_id}")
        return json_file

    except Exception as e:
        logger.error(f"LLM extraction failed for contract {contract_id}: {str(e)}")
        raise RuntimeError(f"LLM extraction failed: {str(e)}")


def _parse_llm_response(raw_text: str) -> dict:
    """
    Parse LLM response text into structured JSON.

    Args:
        raw_text: Raw response from LLM

    Returns:
        dict: Parsed JSON data
    """
    if raw_text.startswith('```'):
        raw_text = raw_text.split('```')[1]
        raw_text = raw_text.lstrip("json").strip()

    return json.loads(raw_text)


def searching(clause: str) -> dict:
    """
    Search for clauses using vector search.

    Args:
        clause: Search query string

    Returns:
        dict: Search results

    Raises:
        RuntimeError: If search fails
    """
    try:
        logger.info(f"Searching for clause: {clause}")
        responses = search_clauses(clause)
        logger.info("Search completed successfully")
        return responses
    except Exception as e:
        logger.error(f"Search failed: {str(e)}")
        raise RuntimeError(f"Search failed: {str(e)}")
