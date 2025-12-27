...existing code...
import logging
from flask import Flask , Response
from .router.uploadpdf import uploadR
from .router.user_search import Search
from .config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SECRET_KEY'] = settings.SECRET_KEY

app.register_blueprint(uploadR, url_prefix='/upload')
app.register_blueprint(Search, url_prefix='/search')

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint."""
    logger.info("Health check requested")
    return Response("Contract Clause Extractor is running")
