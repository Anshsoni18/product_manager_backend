# Product Manager API

A FastAPI-based backend service for managing products and categories with user authentication and role-based access control.

## Features

- **User Authentication**: JWT-based authentication with login functionality
- **Product Management**: Create and retrieve products with colors, tags, and pricing
- **Category Management**: Admin-only category management with product counts
- **Role-based Access Control**: Different permissions for users and admins
- **Database Integration**: MySQL database with SQLAlchemy ORM
- **CORS Support**: Configured for frontend integration
- **API Documentation**: Automatic OpenAPI/Swagger documentation

## Tech Stack

- **Framework**: FastAPI
- **Database**: MySQL with PyMySQL driver
- **ORM**: SQLAlchemy
- **Authentication**: JWT tokens with python-jose
- **Password Hashing**: bcrypt
- **Validation**: Pydantic
- **Server**: Uvicorn

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── endpoints/
│   │       ├── auth.py          # Authentication endpoints
│   │       ├── categories.py    # Category management
│   │       └── products.py      # Product management
│   ├── core/
│   │   ├── auth.py              # Authentication utilities
│   │   └── config.py            # Configuration settings
│   ├── db/
│   │   ├── database.py          # Database connection
│   │   └── models.py            # SQLAlchemy models
│   └── schemas/
│       └── schemas.py           # Pydantic schemas
├── main.py                      # FastAPI application entry point
├── init_db.py                   # Database initialization script
└── requirements.txt             # Python dependencies
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   DATABASE_URL=mysql+pymysql://username:password@localhost:3306/product_manager
   SECRET_KEY=your-super-secret-key-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ALLOWED_ORIGINS=["http://localhost:5173", "http://127.0.0.1:5173"]
   ```

5. **Set up MySQL database**
   - Install MySQL server
   - Create a database named `product_manager`
   - Update the `DATABASE_URL` in your `.env` file with your MySQL credentials

6. **Initialize the database**
   ```bash
   python init_db.py
   ```

## Running the Application

1. **Start the development server**
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access the API**
   - API Base URL: `http://localhost:8000`
   - Interactive API docs: `http://localhost:8000/docs`
   - Alternative docs: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /api/users/login` - User login (returns JWT token)

### Products (Requires Authentication)
- `GET /api/products/` - Get all products
- `POST /api/products/` - Create a new product

### Categories (Admin Only)
- `GET /api/categories/` - Get all categories with product counts

## Data Models

### User
- `id`: Primary key
- `email`: Unique email address
- `username`: Unique username
- `hashed_password`: Bcrypt hashed password
- `role`: User role (user/admin)
- `is_active`: Account status
- `created_at`: Creation timestamp

### Category
- `id`: Primary key
- `name`: Category name
- `description`: Optional description
- `created_at`: Creation timestamp
- `products`: Relationship to products

### Product
- `id`: Primary key
- `name`: Product name
- `price`: Product price
- `colors`: JSON array of available colors
- `tags`: JSON array of product tags
- `category_id`: Foreign key to category
- `created_at`: Creation timestamp

## Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. **Login**: Send POST request to `/api/users/login` with email/username and password
2. **Token**: Include the returned `access_token` in the `Authorization` header as `Bearer <token>`
3. **Expiration**: Tokens expire after 30 minutes (configurable)

Example:
```bash
curl -X POST "http://localhost:8000/api/users/login" \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "password123"}'
```

## Example Usage

### 1. Login
```bash
curl -X POST "http://localhost:8000/api/users/login" \
     -H "Content-Type: application/json" \
     -d '{"email": "admin@example.com", "password": "admin123"}'
```

### 2. Create a Product
```bash
curl -X POST "http://localhost:8000/api/products/" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Wireless Headphones",
       "price": 99.99,
       "colors": ["black", "white", "blue"],
       "tags": ["electronics", "audio", "wireless"],
       "category_id": 1
     }'
```

### 3. Get All Products
```bash
curl -X GET "http://localhost:8000/api/products/" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Configuration

The application can be configured through environment variables:

- `DATABASE_URL`: MySQL database connection string
- `SECRET_KEY`: Secret key for JWT token signing
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes
- `ALLOWED_ORIGINS`: CORS allowed origins (JSON array)

## Development

### Database Migrations
The application uses SQLAlchemy's `create_all()` method to create tables. For production, consider using Alembic for proper database migrations.

### Adding New Endpoints
1. Create endpoint functions in the appropriate file under `app/api/endpoints/`
2. Add corresponding schemas in `app/schemas/schemas.py`
3. Include the router in `main.py`

### Testing
The API includes automatic OpenAPI documentation at `/docs` for testing endpoints interactively.

## Security Considerations

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive configuration
- Implement proper password policies
- Consider rate limiting for production use
- Use HTTPS in production
- Regularly update dependencies

## License

This project is licensed under the MIT License.
