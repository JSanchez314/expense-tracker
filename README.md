# 💰 Expense Tracker API

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)](https://djangoproject.com)
[![DRF](https://img.shields.io/badge/DRF-3.14.0-red.svg)](https://django-rest-framework.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13-blue.svg)](https://postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A professional Django REST API for tracking personal expenses with JWT authentication, built using Clean Architecture principles.

## ✨ Features

- 🔐 **JWT Authentication** - Secure user registration and login
- 💸 **Expense Management** - Create, list, and categorize expenses
- 📊 **Analytics** - Expense summaries and category breakdowns
- 🐘 **PostgreSQL** - Robust database with proper relationships
- 🐳 **Docker Ready** - Full containerization with Docker Compose
- 🧪 **Comprehensive Tests** - Unit and integration tests with pytest
- 🏗️ **Clean Architecture** - Domain-driven design with clear separation of concerns
- 📝 **API Documentation** - Well-documented endpoints with examples

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/expense-tracker-api.git
cd expense-tracker-api
```

### 2. Production Mode (Recommended)
```bash
docker-compose up --build
```

This automatically:
- ⏳ Waits for PostgreSQL to be ready
- 🔄 Runs database migrations
- 🧪 Executes all tests
- ✅ Starts server only if tests pass
- 🌐 Server available at `http://localhost:8000`

### 3. Development Mode (Optional)
For development without automatic tests:
```bash
docker-compose -f docker-compose.dev.yml up --build
```

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| `POST` | `/auth/register/` | Register new user | ❌ |
| `POST` | `/auth/login/` | Login and get JWT tokens | ❌ |

### Expenses
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| `POST` | `/expenses/` | Create new expense | ✅ |
| `GET` | `/expenses/` | List user's expenses | ✅ |
| `GET` | `/expenses/summary/` | Get expense summary | ✅ |

## 🔧 API Usage Examples

### 1. Register a User
```bash
curl -X POST http://localhost:8000/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "securepass123"
  }'
```

**Response:**
```json
{
  "message": "User registered successfully"
}
```

### 2. Login
```bash
curl -X POST http://localhost:8000/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "securepass123"
  }'
```

**Response:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 3. Create an Expense
```bash
curl -X POST http://localhost:8000/expenses/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "amount": "25.50",
    "category": "Food"
  }'
```

**Response:**
```json
{
  "amount": "25.50",
  "category": "Food",
  "date": "2025-08-07T14:30:00Z"
}
```

### 4. Get Expense Summary
```bash
curl -X GET http://localhost:8000/expenses/summary/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Response:**
```json
{
  "total": 125.75,
  "categories": {
    "Food": 75.50,
    "Transport": 30.25,
    "Entertainment": 20.00
  }
}
```

## 🧪 Testing

### Automatic Testing (Production Mode)
Tests run automatically on startup. Server only starts if all tests pass.

### Manual Testing
```bash
# Run all tests
docker-compose exec web pytest

# Run with verbose output
docker-compose exec web pytest -v

# Run specific test file
docker-compose exec web pytest apps/expenses/tests/test_services.py
```

### Test Coverage
- ✅ Unit tests for business logic
- ✅ Integration tests for API endpoints
- ✅ Authentication flow tests
- ✅ Edge cases and error handling

## 🏗️ Architecture

This project implements **Clean Architecture** with clear separation of concerns:

```
apps/
├── expenses/
│   ├── domain/          # Business entities and rules
│   ├── application/     # Use cases and services
│   └── adapters/
│       ├── input/       # REST API (views, serializers)
│       └── output/      # Database (models, repositories)
└── users/
    └── adapters/
        └── input/       # Authentication endpoints
```

### Layers:
- **🎯 Domain Layer**: Core business logic, entities, and exceptions
- **⚙️ Application Layer**: Use cases, services, and business workflows
- **🔌 Adapters Layer**: External interfaces (REST API, Database)

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| **Backend** | Django 4.2.7, Django REST Framework 3.14.0 |
| **Authentication** | JWT (djangorestframework-simplejwt) |
| **Database** | PostgreSQL 13 |
| **Testing** | pytest, pytest-django |
| **Containerization** | Docker, Docker Compose |
| **Code Quality** | Clean Architecture, Repository Pattern |

## 🔧 Development Setup

### Local Development (without Docker)

1. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment:**
```bash
cp .env.example .env
# Edit .env with your database settings
```

4. **Run migrations:**
```bash
python manage.py migrate
```

5. **Start development server:**
```bash
python manage.py runserver
```

### Useful Commands

```bash
# Create superuser
docker-compose exec web python manage.py createsuperuser

# Access Django shell
docker-compose exec web python manage.py shell

# View logs
docker-compose logs -f web

# Stop services
docker-compose down
```

## 📊 Project Structure

```
expense-tracker-api/
├── 📁 apps/
│   ├── 📁 expenses/         # Expense management
│   └── 📁 users/            # User authentication
├── 📁 config/               # Django configuration
├── 🐳 docker-compose.yml    # Production setup
├── 🐳 docker-compose.dev.yml # Development setup
├── 🐳 Dockerfile            # Container definition
├── 📋 requirements.txt      # Python dependencies
├── ⚙️ pytest.ini           # Test configuration
├── 🔧 entrypoint.sh         # Production startup script
├── 🔧 entrypoint-dev.sh     # Development startup script
└── 📖 README.md             # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Django and Django REST Framework
- Inspired by Clean Architecture principles
- Containerized with Docker for easy deployment

---

**Made with ❤️ for expense tracking**