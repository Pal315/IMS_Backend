# IMS Backend

Investment Management System (IMS) Backend built with Django, Django REST Framework, PostgreSQL, and Appwrite authentication.

## Project Structure

```
IMS_Backend/
├── ims_backend/          # Main Django project settings
├── core/                 # Core utilities and Appwrite integration
├── clients/              # Client management (Client Master, Investment Avenues)
├── investments/          # Investment portfolio management (10 investment types)
├── notifications/        # Notification system
├── reports/              # Reporting and analytics
├── accounts/             # User management (Appwrite integration)
├── venv/                 # Virtual environment
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables
├── setup_database.py     # Database setup script
└── manage.py            # Django management script
```

## Database Schema

The system includes the following main entities:

### Core Entities
- **Client Master**: Core client information (PAN, Aadhaar, contact details)
- **Investment Avenue Master**: Types of investment avenues
- **Client Detail Master**: Links clients to their investments

### Investment Types (10 specific tables)
1. **Equity**: Stock investments with broker details
2. **Demat**: Demat account information
3. **Debt**: Debt securities and bonds
4. **Fixed Deposit**: Bank FDs with interest rates
5. **Mutual Fund**: MF investments with AMC details
6. **PPF**: Public Provident Fund accounts
7. **NSC/NSS**: National Savings Certificates
8. **NPS**: National Pension System
9. **Bullion**: Gold and silver investments
10. **Real Estate**: Property investments

## Prerequisites

1. **Python 3.8+**
2. **PostgreSQL 12+**
3. **Appwrite Account** (for authentication)

## Setup Instructions

### 1. Install PostgreSQL

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

**Windows:**
Download and install from [PostgreSQL official website](https://www.postgresql.org/download/)

### 2. Create Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database and user
CREATE DATABASE ims_db;
CREATE USER ims_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE ims_db TO ims_user;
\q
```

### 3. Configure Environment

Update `.env` file with your database credentials:

```env
# Django Settings
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# PostgreSQL Database
DB_NAME=ims_db
DB_USER=ims_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# Appwrite Configuration
APPWRITE_ENDPOINT=https://cloud.appwrite.io/v1
APPWRITE_PROJECT_ID=your_project_id
APPWRITE_API_KEY=your_api_key

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 4. Setup Django Project

```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional, for admin access)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

## API Endpoints

- **Admin Panel**: `http://localhost:8000/admin/`
- **API Root**: `http://localhost:8000/api/`
- **Authentication**: `http://localhost:8000/api/auth/`
- **Clients**: `http://localhost:8000/api/clients/`
- **Investments**: `http://localhost:8000/api/investments/`
- **Notifications**: `http://localhost:8000/api/notifications/`
- **Reports**: `http://localhost:8000/api/reports/`

## Authentication

The system uses **Appwrite** for authentication:

1. **JWT Token Authentication**: All API requests require a valid JWT token
2. **Automatic User Sync**: Django users are automatically created/updated from Appwrite
3. **Middleware Integration**: Custom middleware handles token verification

### Frontend Integration

Include the JWT token in your API requests:

```javascript
// Example API call
const response = await fetch('http://localhost:8000/api/clients/', {
  headers: {
    'Authorization': `Bearer ${appwriteJWTToken}`,
    'Content-Type': 'application/json'
  }
});
```

## Features

- **PostgreSQL Database**: Robust, scalable database for production
- **Appwrite Authentication**: Modern authentication service
- **Django REST Framework**: RESTful API development
- **CORS Support**: Cross-origin resource sharing for frontend integration
- **Modular Architecture**: Separate apps for different functionalities
- **Admin Interface**: Full Django admin for data management
- **Data Validation**: Comprehensive field validation and constraints

## Database Models

### Client Management
- `ClientMaster`: Core client information with PAN/Aadhaar validation
- `InvestmentAvenueMaster`: Investment types (Equity, FD, MF, etc.)
- `ClientDetailMaster`: Links clients to specific investments

### Investment Types
Each investment type has its own model with specific fields:
- **Equity**: Stock symbols, broker codes, buy/sell prices
- **Mutual Fund**: AMC, fund types, NAV, folio numbers
- **Fixed Deposit**: Bank details, interest rates, maturity dates
- **Real Estate**: Property types, addresses, valuations
- And 6 more investment types...

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Database Reset
```bash
python manage.py flush
python manage.py migrate
```

## Production Deployment

1. Update `DEBUG=False` in settings
2. Configure production database
3. Set up proper CORS origins
4. Configure Appwrite production endpoints
5. Use environment variables for sensitive data

## Next Steps

1. Implement API serializers and viewsets
2. Add data validation and business logic
3. Create reporting and analytics features
4. Set up automated testing
5. Add API documentation with Swagger/OpenAPI
