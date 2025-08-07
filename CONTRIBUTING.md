# Contributing to Expense Tracker API

Thank you for your interest in contributing to the Expense Tracker API! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites

- Docker and Docker Compose
- Git
- Basic knowledge of Python, Django, and REST APIs

### Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd expenses_tracker
   ```

2. **Environment Setup**
   ```bash
   cp .env.example .env
   # Edit .env with your local settings if needed
   ```

3. **Start Development Environment**
   ```bash
   docker-compose -f docker-compose.dev.yml up --build
   ```

4. **Run Tests**
   ```bash
   docker-compose exec web pytest
   ```

## 🏗️ Architecture

This project follows **Clean Architecture** principles:

- **Domain Layer** (`domain/`): Business logic and entities
- **Application Layer** (`application/`): Use cases and services
- **Adapters Layer** (`adapters/`): External interfaces
  - Input adapters: REST API views and serializers
  - Output adapters: Database repositories and ORM models

## 📝 Code Style

### Python Code Style
- Follow PEP 8
- Use meaningful variable and function names
- Add docstrings to all classes and public methods
- Maximum line length: 88 characters (Black formatter)

### Django Conventions
- Use Django's built-in features when possible
- Follow Django naming conventions
- Use Django's authentication system
- Implement proper error handling

### API Design
- Follow RESTful principles
- Use appropriate HTTP status codes
- Provide clear error messages
- Include proper API documentation

## 🧪 Testing

### Test Requirements
- All new features must include tests
- Maintain or improve test coverage
- Tests should be fast and isolated
- Use meaningful test names that describe the scenario

### Test Types
- **Unit Tests**: Test individual components in isolation
- **Integration Tests**: Test API endpoints and database interactions
- **Service Tests**: Test business logic layer

### Running Tests
```bash
# Run all tests
docker-compose exec web pytest

# Run specific test file
docker-compose exec web pytest apps/expenses/tests/test_services.py

# Run with coverage
docker-compose exec web pytest --cov=apps
```

## 🔄 Development Workflow

### Branch Naming
- `feature/description` - New features
- `bugfix/description` - Bug fixes
- `hotfix/description` - Critical fixes
- `refactor/description` - Code refactoring

### Commit Messages
Use conventional commit format:
```
type(scope): description

Examples:
feat(api): add expense summary endpoint
fix(auth): resolve JWT token validation issue
docs(readme): update installation instructions
test(expenses): add unit tests for expense service
```

### Pull Request Process

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**
   - Write code following the style guidelines
   - Add tests for new functionality
   - Update documentation if needed

3. **Test Your Changes**
   ```bash
   docker-compose exec web pytest
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat(scope): your descriptive message"
   ```

5. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## 📋 Checklist for Contributors

Before submitting a pull request, ensure:

- [ ] Code follows the project's style guidelines
- [ ] All tests pass
- [ ] New features include appropriate tests
- [ ] Documentation is updated if needed
- [ ] Commit messages follow conventional format
- [ ] No sensitive information is committed
- [ ] Docker containers build successfully

## 🐛 Bug Reports

When reporting bugs, please include:

- **Description**: Clear description of the issue
- **Steps to Reproduce**: Detailed steps to reproduce the bug
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: OS, Docker version, etc.
- **Logs**: Relevant error messages or logs

## 💡 Feature Requests

For feature requests, please provide:

- **Use Case**: Why is this feature needed?
- **Description**: Detailed description of the proposed feature
- **Acceptance Criteria**: How will we know the feature is complete?
- **Additional Context**: Any other relevant information

## 📚 Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
- [Docker Documentation](https://docs.docker.com/)

## 🤝 Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Maintain a professional environment

## 📞 Getting Help

If you need help or have questions:

- Check existing issues and documentation
- Create a new issue with the `question` label
- Be specific about what you're trying to achieve

Thank you for contributing to the Expense Tracker API! 🎉