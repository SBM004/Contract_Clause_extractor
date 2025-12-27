# Contributing Guide

We welcome contributions from the community! This document provides guidelines for contributing to the Contract Clause Extractor project.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Git
- Familiarity with Flask, OpenSearch, and MySQL

### Development Setup
1. Fork and clone the repository
2. Set up the development environment as described in the [README](README.md)
3. Install development dependencies: `pip install -r requirements-dev.txt`
4. Set up pre-commit hooks: `pre-commit install`

## 💻 Development Workflow

### 1. Choose an Issue
- Check [GitHub Issues](https://github.com/yourusername/contract-clause-extractor/issues) for open tasks
- Comment on the issue to indicate you're working on it
- For new features, create an issue first to discuss the approach

### 2. Create a Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/issue-number-description
```

### 3. Make Changes
- Follow the existing code style and architecture
- Write tests for new functionality
- Update documentation as needed
- Ensure all tests pass: `pytest tests/`
- Run linting: `flake8 src tests`

### 4. Commit Changes
```bash
git add .
git commit -m "feat: add new feature description

- What was changed
- Why it was changed
- How it was implemented"
```

Use conventional commit format:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation
- `refactor:` for code restructuring
- `test:` for test additions

### 5. Submit Pull Request
- Push your branch to GitHub
- Create a pull request with a clear description
- Reference related issues
- Request review from maintainers

## 📝 Code Standards

### Python Style
- Follow [PEP 8](https://pep8.org/) style guide
- Use [Black](https://black.readthedocs.io/) for automatic formatting
- Add type hints for function parameters and return values
- Write comprehensive docstrings

### Code Quality
- Follow SOLID principles and DRY (Don't Repeat Yourself)
- Keep functions small and focused (single responsibility)
- Use meaningful variable and function names
- Add comments for complex logic

### Security
- Never commit secrets or credentials
- Use environment variables for configuration
- Validate all user inputs
- Follow secure coding practices

## 🧪 Testing

### Writing Tests
- Place tests in `tests/` directory
- Name test files as `test_*.py`
- Use descriptive test method names: `test_should_do_something`
- Aim for high test coverage (>80%)

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific tests
pytest tests/test_specific.py
```

## 📚 Documentation

### Code Documentation
- Add docstrings to all public functions and classes
- Use Google style docstrings
- Document parameters, return values, and exceptions

### Project Documentation
- Update README.md for significant changes
- Update CHANGELOG.md for all changes
- Update API documentation for endpoint changes

## 🔍 Code Review Process

### Before Submitting
- [ ] Tests pass: `pytest tests/`
- [ ] Code linted: `flake8 src tests`
- [ ] Type checked: `mypy src`
- [ ] Documentation updated
- [ ] Pre-commit hooks pass

### Review Criteria
- Code quality and readability
- Test coverage and correctness
- Security considerations
- Performance implications
- Documentation completeness

## 🎯 Areas for Contribution

### High Priority
- Additional LLM provider integrations
- Improved error handling and logging
- Performance optimizations
- API rate limiting and authentication

### Medium Priority
- Additional test coverage
- Docker containerization
- Monitoring and metrics
- CLI interface

### Future Enhancements
- Multi-language support
- Advanced search filters
- Contract comparison features
- Integration with legal databases

## 📞 Getting Help

- **Issues**: Use GitHub Issues for bugs and feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas
- **Security**: See [SECURITY.md](../SECURITY.md) for vulnerability reports

## 🙏 Recognition

Contributors will be acknowledged in:
- CHANGELOG.md for significant contributions
- GitHub repository contributors list
- Project documentation

Thank you for contributing to Contract Clause Extractor! 🎉
