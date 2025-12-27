#!/usr/bin/env python3
"""
Entry point for the Contract Clause Extractor application.
"""

from src.app import app

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=2000, debug=False)
