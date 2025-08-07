# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-08-07

### Added
- 🎉 Initial release of Expense Tracker API
- 🔐 JWT-based user authentication system
  - User registration endpoint (`POST /auth/register/`)
  - User login endpoint (`POST /auth/login/`)
- 💸 Complete expense management system
  - Create expenses (`POST /expenses/`)
  - List user expenses (`GET /expenses/`)
  - Expense summary with category breakdown (`GET /expenses/summary/`)
- 🏗️ Clean Architecture implementation
  - Domain layer with business entities and rules
  - Application layer with use cases and services
  - Adapters layer for external interfaces
- 🐘 PostgreSQL database integration
  - Proper database models and relationships
  - Automatic migrations
- 🐳 Docker containerization
  - Production-ready Docker setup
  - Development environment configuration
  - Automatic database initialization
- 🧪 Comprehensive testing suite
  - Unit tests for business logic
  - Integration tests for API endpoints
  - Authentication flow tests
  - Automatic test execution on startup
- 📝 Complete documentation
  - API endpoint documentation with examples
  - Architecture explanation
  - Development setup instructions
  - Contributing guidelines

### Technical Details
- **Backend**: Django 4.2.7 + Django REST Framework 3.14.0
- **Authentication**: JWT tokens with refresh capability
- **Database**: PostgreSQL 13 with proper indexing
- **Testing**: pytest with comprehensive coverage
- **Code Quality**: Full English documentation and comments
- **Architecture**: Domain-Driven Design with Clean Architecture

### Security
- 🔒 JWT token-based authentication
- 🛡️ Input validation at multiple layers
- 🔐 Password hashing with Django's built-in system
- 🚫 Proper error handling without information leakage

### Performance
- ⚡ Optimized database queries
- 📊 Efficient expense summary calculations
- 🔄 Connection pooling with PostgreSQL
- 🐳 Containerized deployment for scalability