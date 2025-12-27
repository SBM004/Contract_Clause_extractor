# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/SemVer).

## [Unreleased]
- Major refactor to enterprise-grade structure
- Moved to modular `src/` package architecture
- Implemented environment variable configuration for all secrets
- Added comprehensive security improvements (GitGuardian compliant)
- Enhanced error handling and logging throughout application
- Added type hints and improved code quality
- Created professional README with architecture overview
- Added testing framework with pytest
- Implemented CI/CD pipeline with GitHub Actions
- Added linting, formatting, and pre-commit hooks
- Improved project structure with clear separation of concerns

## [0.2.0] - 2025-12-27
### Added
- Initial modular codebase with Flask, OpenSearch, and MySQL
- PDF text extraction using PyMuPDF
- LLM integration with Google Gemini and OpenAI
- Vector search functionality with sentence transformers
- REST API for contract upload and clause search
- Basic database schema for contracts and clauses

### Security
- Removed hardcoded credentials
- Basic input validation for file uploads
