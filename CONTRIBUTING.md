# Contributing to ClassificationComparator

Thank you for your interest in contributing to ClassificationComparator! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Testing](#testing)
- [Code Style](#code-style)
- [Submitting Changes](#submitting-changes)

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please be respectful and constructive in your interactions.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Create a new branch for your changes
4. Make your changes
5. Test your changes
6. Submit a pull request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- Docker (optional, for containerized development)

### Local Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ClassificationComparator.git
cd ClassificationComparator

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install
```

### Using Docker

```bash
# Build the Docker image
docker-compose build

# Run the application
docker-compose up
```

## Making Changes

### Branch Naming

Use descriptive branch names:
- `feature/add-new-model` - for new features
- `fix/issue-123` - for bug fixes
- `docs/update-readme` - for documentation
- `refactor/improve-performance` - for refactoring

### Commit Messages

Follow conventional commit format:
```
type(scope): subject

body (optional)

footer (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Example:
```
feat(models): add support for CatBoost classifier

Implement CatBoost classifier with parameter tuning options.
Includes tests and documentation updates.

Closes #123
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_core.py

# Run specific test
pytest tests/test_core.py::TestClassification::test_run_classification_logreg
```

### Writing Tests

- Write tests for all new functionality
- Maintain or improve code coverage
- Use descriptive test names
- Follow existing test patterns

Example:
```python
def test_new_feature():
    """Test description of what is being tested."""
    # Arrange
    input_data = prepare_test_data()

    # Act
    result = function_to_test(input_data)

    # Assert
    assert result is not None
    assert result.accuracy > 0.8
```

## Code Style

### Python Style Guide

We follow PEP 8 with some modifications:
- Line length: 100 characters
- Use Black for formatting
- Use isort for import sorting

### Running Formatters

```bash
# Format code with Black
black .

# Sort imports
isort .

# Check with flake8
flake8 .

# Type checking with mypy
mypy .
```

### Pre-commit Hooks

Pre-commit hooks will automatically format and check your code:
```bash
# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## Submitting Changes

### Pull Request Process

1. **Update your fork**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Push your changes**
   ```bash
   git push origin your-branch-name
   ```

3. **Create Pull Request**
   - Go to the GitHub repository
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

### PR Guidelines

- **Title**: Clear and descriptive
- **Description**: Explain what and why
- **Testing**: Describe how you tested
- **Screenshots**: Include for UI changes
- **Documentation**: Update if needed
- **Breaking Changes**: Clearly mark them

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How has this been tested?

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
- [ ] No new warnings
```

## Adding New Models

To add a new classification or regression model:

1. Create model file in `classifier_models/` or `regressor_models/`
2. Implement the model class following existing patterns
3. Register the model in `model_registry.py`
4. Add tests in `tests/`
5. Update documentation

Example structure:
```python
"""New model implementation."""
from sklearn.base import BaseEstimator

class NewModel(BaseEstimator):
    def __init__(self, param1=default1):
        self.param1 = param1

    def fit(self, X, y):
        # Implementation
        return self

    def predict(self, X):
        # Implementation
        return predictions
```

## Questions or Issues?

- Check existing issues and discussions
- Create a new issue for bugs or feature requests
- Join our community discussions
- Contact maintainers if needed

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

Thank you for contributing to ClassificationComparator! 🎉
