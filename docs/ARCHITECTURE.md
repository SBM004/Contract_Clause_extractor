# Architecture Overview

## Problem Statement

Legal professionals and organizations need efficient ways to:
- Extract structured clauses from unstructured PDF contracts
- Search through contract clauses using natural language queries
- Maintain secure, versioned contract databases
- Scale clause extraction and search operations

## High-Level Architecture

This application follows a modular, service-oriented architecture with clear separation of concerns:

### Directory Structure
```
contract-clause-extractor/
├── src/                    # Core application code
│   ├── app.py             # Flask application entry point
│   ├── database.py        # Database operations
│   ├── init_db.py         # Database initialization
│   ├── config/            # Configuration management
│   ├── router/            # API route handlers
│   ├── services/          # Business logic services
│   └── utils/             # Utility functions
├── config/                # Environment-specific configuration
├── tests/                 # Unit and integration tests
├── docs/                  # Documentation
├── scripts/               # Automation utilities
└── requirements*.txt      # Python dependencies
```

### Core Components

#### 1. PDF Processing (`src/utils/extractor.py`)
- **Purpose**: Extract text from PDF documents using PyMuPDF
- **Responsibilities**:
  - PDF parsing and text extraction
  - Token length estimation
  - File size validation
- **Dependencies**: PyMuPDF, tiktoken

#### 2. LLM Integration (`src/services/llm.py`)
- **Purpose**: Intelligent clause extraction using Large Language Models
- **Responsibilities**:
  - Contract type classification
  - Clause identification and extraction
  - Chunked processing for large documents
- **Providers**: Google Gemini, OpenAI GPT
- **Dependencies**: google-genai, openai

#### 3. Vector Search (`src/services/opensearch.py`)
- **Purpose**: Semantic search through extracted clauses
- **Responsibilities**:
  - Vector indexing of clauses
  - KNN-based similarity search
  - Search result ranking
- **Backend**: OpenSearch with sentence transformers
- **Dependencies**: opensearch-py, transformers

#### 4. Data Persistence (`src/database.py`)
- **Purpose**: Store and retrieve contract and clause data
- **Responsibilities**:
  - Contract metadata storage
  - Clause data persistence
  - Database connection management
- **Backend**: MySQL
- **Dependencies**: mysql-connector-python

#### 5. API Layer (`src/router/`)
- **Purpose**: RESTful API endpoints
- **Responsibilities**:
  - File upload handling
  - Search query processing
  - Error response formatting
- **Framework**: Flask Blueprints

#### 6. Configuration (`config/settings.py`)
- **Purpose**: Centralized configuration management
- **Responsibilities**:
  - Environment variable loading
  - Settings validation
  - Connection string generation
- **Features**: Type-safe settings, validation

## Data Flow

### Contract Upload Flow
1. **Upload**: Client sends PDF via `/upload` endpoint
2. **Validation**: Check file type, size, and format
3. **Extraction**: Extract text from PDF using PyMuPDF
4. **Token Estimation**: Calculate token count for processing strategy
5. **LLM Processing**: Send to Google Gemini for clause extraction
6. **Database Storage**: Store contract and clauses in MySQL
7. **Indexing**: Index clauses in OpenSearch for search
8. **Response**: Return processing confirmation

### Search Flow
1. **Query**: Client sends search query via `/search` endpoint
2. **Validation**: Validate query parameters
3. **Vector Search**: Query OpenSearch for similar clauses
4. **Ranking**: Rank results by relevance
5. **Response**: Return search results with metadata

## Design Principles

### SOLID Principles
- **Single Responsibility**: Each module has one clear purpose
- **Open/Closed**: Easy to extend without modifying existing code
- **Liskov Substitution**: Interfaces are substitutable
- **Interface Segregation**: Minimal, focused interfaces
- **Dependency Inversion**: Depend on abstractions, not concretions

### Security by Design
- No hardcoded secrets or credentials
- Environment-based configuration
- Input validation and sanitization
- Least privilege access patterns
- Comprehensive error handling

### Scalability Considerations
- Stateless API design
- External service dependencies (LLM, Search, DB)
- Asynchronous processing potential
- Configurable resource limits

## Error Handling

### Strategy
- Use custom exceptions for business logic errors
- Log errors with appropriate levels (DEBUG, INFO, WARNING, ERROR)
- Return structured error responses to clients
- Graceful degradation where possible

### Error Types
- `RuntimeError`: Processing failures
- `ValueError`: Invalid input data
- `ConnectionError`: Service connectivity issues
- `TimeoutError`: Service response timeouts

## Testing Strategy

### Unit Tests
- Test individual functions and methods
- Mock external dependencies
- Focus on business logic validation

### Integration Tests
- Test component interactions
- Validate data flow between services
- End-to-end API testing

### Coverage Goals
- Minimum 80% code coverage
- Critical path 95% coverage
- Regular coverage reporting

## Deployment Considerations

### Environment Setup
- Docker containerization
- Environment-specific configurations
- Secret management via environment variables

### Monitoring
- Application logging with structured format
- Health check endpoints
- Performance metrics collection

### Scalability
- Horizontal scaling with load balancer
- Database connection pooling
- Caching layer for frequently accessed data

## Security Considerations

### Data Protection
- Encrypt sensitive data at rest and in transit
- Access control based on user roles
- Audit logging for data access

### API Security
- Input validation and sanitization
- Rate limiting to prevent abuse
- Authentication and authorization

### Infrastructure Security
- Regular security updates
- Network segmentation
- Secure configuration management

## Extensibility

### Adding New Extractors
1. Implement new extractor class in `src/utils/`
2. Update configuration to support new extractor
3. Add unit tests
4. Update API routes if needed

### Adding New Search Backends
1. Implement search service in `src/services/`
2. Update configuration for new backend
3. Implement common search interface
4. Add integration tests

### Adding New LLM Providers
1. Create new LLM service module
2. Implement common interface
3. Update configuration
4. Add provider-specific error handling

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.
