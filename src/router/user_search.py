import logging
from flask import Blueprint, request, jsonify
from ..services.llm import searching

logger = logging.getLogger(__name__)

Search = Blueprint("Search", __name__)

@Search.route('/', methods=['POST'])
def searches():
    try:
        logger.info("Received search request")
        body = request.get_json()
        if not body or "clause" not in body:
            logger.warning("Invalid request body")
            return jsonify({"error": "Missing 'clause' in request body"}), 400

        clause = body["clause"]
        logger.info(f"Searching for clause: {clause}")
        responses = searching(clause)

        logger.info("Search completed successfully")
        return jsonify(responses), 200

    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        return jsonify({"error": "Internal Server Error", "details": str(e)}), 500
