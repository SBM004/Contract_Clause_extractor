# Contract Clause Extractor

[![CI](https://github.com/yourusername/contract-clause-extractor/workflows/CI/badge.svg)](https://github.com/yourusername/contract-clause-extractor/actions)
[![Coverage](https://codecov.io/gh/yourusername/contract-clause-extractor/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/contract-clause-extractor)

A professional, enterprise-grade Python application for extracting and indexing legal clauses from PDF contracts using Large Language Models (LLMs), vector search, and relational databases. Built with security, modularity, and scalability in mind.

## 🎯 Problem Statement

Legal professionals and organizations need efficient ways to:
- Extract structured clauses from unstructured PDF contracts
- Search through contract clauses using natural language queries
- Maintain secure, versioned contract databases
- Scale clause extraction and search operations

## 🏗️ Architecture Overview

This application follows a modular, service-oriented architecture with clear separation of concerns:

### Core Components
- **PDF Processing**: Extract text from PDF documents using PyMuPDF
- **LLM Integration**: Use Google Gemini and OpenAI for intelligent clause extraction
- **Vector Search**: Index clauses using OpenSearch with sentence transformers
- **Data Persistence**: Store contracts and clauses in MySQL with proper relationships
- **REST API**: Flask-based API for document upload and semantic search

### Technology Stack
- **Backend**: Python 3.8+, Flask
- **AI/ML**: Google Gemini, OpenAI GPT, Sentence Transformers
- **Search**: OpenSearch with KNN vectors
- **Database**: MySQL
- **Processing**: PyTorch, LangChain, TikToken

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MySQL database
- OpenSearch instance
- API keys for Google Gemini and OpenAI

### Setup
1. Clone the repository
2. Create a virtual environment and activate it
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in your secrets
5. Set up MySQL and OpenSearch (see docs/ARCHITECTURE.md)
6. Run the app: `python run.py`

## 📡 API Usage

### Upload Contract
```bash
POST /upload
Content-Type: multipart/form-data

file: <PDF file>
```

### Search Clauses
```bash
POST /search
Content-Type: application/json

{
  "clause": "confidentiality agreement terms"
}
```

## 🧪 Testing

Run the test suite:
```bash
pytest tests/ --cov=src --cov-report=html
```

Run specific tests:
```bash
pytest tests/test_tiktoken.py
```

## 🛠️ Development

### Code Quality
- **Linting**: `flake8 src tests`
- **Formatting**: `black src tests`
- **Type checking**: `mypy src`

### Project Structure
```
contract-clause-extractor/
├── src/                    # Core application code
│   ├── __init__.py
│   ├── app.py             # Flask application
│   ├── database.py        # Database operations
│   ├── init_db.py         # Database initialization
│   ├── router/            # API routes
│   ├── services/          # Business logic services
│   └── utils/             # Utility functions
├── tests/                 # Unit and integration tests
├── docs/                  # Documentation
├── config/                # Configuration files
├── scripts/               # Automation scripts
├── .env.example           # Environment template
├── pyproject.toml         # Project configuration
├── requirements.txt       # Dependencies
└── run.py                 # Application entry point
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](docs/CONTRIBUTING.md) for details.

### Development Workflow
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Security

This application handles sensitive legal documents. Please review our [Security Policy](SECURITY.md) for responsible disclosure and secure development practices.

## 📚 Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [API Documentation](docs/API.md)
- [Contributing Guide](docs/CONTRIBUTING.md)
- [Changelog](docs/CHANGELOG.md)
