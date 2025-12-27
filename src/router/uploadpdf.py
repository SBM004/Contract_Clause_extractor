"""
PDF upload route handler.
"""

import logging
import os
import uuid
from flask import Blueprint, request, jsonify
from ..utils.extractor import extractor
from ..database import store_database
from ..services.opensearch import index_clauses
from ..config import settings

logger = logging.getLogger(__name__)

# Make sure upload folder exists
os.makedirs(settings.UPLOAD_FOLDER, exist_ok=True)

uploadR = Blueprint("uploadR", __name__)


@uploadR.route('/', methods=['GET', 'POST'])
def uploading():
    """
    Handle PDF file uploads for contract clause extraction.

    GET: Health check for upload endpoint
    POST: Process uploaded PDF file

    Returns:
        JSON response with processing status or error
    """
    try:
        if request.method == 'POST':
            logger.info("Received file upload request")

            if "file" not in request.files:
                logger.warning("No file part in request")
                return jsonify({"error": "No file part"}), 400

            file = request.files["file"]
            if file.filename == "":
                logger.warning("No file selected")
                return jsonify({"error": "No selected file"}), 400

            # Check file size
            file.seek(0, os.SEEK_END)
            file_size = file.tell()
            file.seek(0)
            if file_size > settings.MAX_FILE_SIZE:
                logger.warning(f"File too large: {file_size} bytes > {settings.MAX_FILE_SIZE}")
                return jsonify({"error": f"File too large (max {settings.MAX_FILE_SIZE} bytes)"}), 400

            if not file.filename.lower().endswith(".pdf"):
                logger.warning(f"Invalid file type: {file.filename}")
                return jsonify({"error": "Invalid file type. Only PDFs allowed."}), 400

            file_id = str(uuid.uuid4())
            logger.info(f"Processing file: {file.filename} with ID: {file_id}")

            result = extractor(file, file_id)
            if "error" in result:
                logger.error(f"Extraction failed: {result.get('error')}")
                return jsonify({"error": "Processing Error", "details": result.get("error")}), 400

            result = store_database(result, file_id, file.filename)
            responses = index_clauses(result, file_id)

            logger.info(f"Successfully processed contract: {file_id}")
            return jsonify(responses), 200

        else:
            return jsonify({"message": "Upload endpoint ready"}), 200

    except RuntimeError as e:
        logger.error(f"Processing error: {str(e)}")
        return jsonify({"error": "Processing Error", "details": str(e)}), 400

    except Exception as e:
        logger.error(f"Internal server error: {str(e)}")
        return jsonify({"error": "Internal Server Error", "details": str(e)}), 500
