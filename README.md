# FastAPI Advanced Project

A production-ready FastAPI application demonstrating advanced features including authentication, RBAC, PostgreSQL integration, Redis caching, and AWS S3 integration.

## 🚀 Features

- **Authentication & Authorization**

  - JWT-based authentication
  - Role-based access control (Admin, Moderator, User)
  - Secure password hashing with bcrypt

- **Database Integration**

  - PostgreSQL with SQLAlchemy ORM
  - Alembic migrations
  - Complex relationships (One-to-Many, Many-to-Many)

- **Caching**

  - Redis integration
  - Decorator-based cache implementation
  - Configurable cache expiration

- **File Management**

  - AWS S3 integration
  - File upload/download
  - Mime type validation
  - Secure URL generation

- **API Features**
  - CRUD operations for posts
  - Tag management
  - File attachments
  - User management

## 🛠️ Tech Stack

- **Backend Framework**: FastAPI 0.104.1
- **ASGI Server**: Uvicorn
- **Database**: PostgreSQL 15
- **ORM**: SQLAlchemy 2.0.23
- **Caching**: Redis 7
- **Storage**: AWS S3
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Passlib with Bcrypt
- **Container**: Docker & Docker Compose
- **CI/CD**: AWS CodeBuild & CodeDeploy

## 📦 Project Structure

```
fastapi-project/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application instance
│   ├── database.py       # Database configuration
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas
│   ├── crud.py          # Database operations
│   ├── auth.py          # Authentication logic
│   ├── cache.py         # Redis cache implementation
│   ├── s3.py            # AWS S3 utilities
│   ├── dependencies.py   # FastAPI dependencies
│   └── routers/         # API routes
│       ├── auth.py      # Authentication endpoints
│       ├── posts.py     # Post management
│       └── files.py     # File operations
├── alembic/             # Database migrations
├── deploy/              # Deployment configurations
├── requirements.txt     # Python dependencies
├── Dockerfile          # Container configuration
├── docker-compose.yml  # Service orchestration
└── .env               # Environment variables
```

## 🔑 Key Components

### Models

- **User**: Authentication and profile data
- **Post**: Content management
- **Tag**: Content categorization
- **File**: S3 file management

### API Endpoints

#### Authentication

- `POST /auth/register` - User registration
- `POST /auth/login` - User login (JWT token)
- `GET /auth/me` - Current user info

#### Posts

- `GET /posts/` - List posts
- `POST /posts/` - Create post
- `GET /posts/{id}` - Get post
- `PUT /posts/{id}` - Update post
- `DELETE /posts/{id}` - Delete post

#### Files

- `POST /files/upload` - Upload file to S3
- `GET /files/` - List user's files
- `GET /files/{id}/download-url` - Get download URL
- `DELETE /files/{id}` - Delete file

## 🚀 Getting Started

1. **Clone the repository**

2. **Set up environment variables**:

   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/db
   SECRET_KEY=your-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   REDIS_HOST=localhost
   REDIS_PORT=6379
   AWS_ACCESS_KEY_ID=your-key
   AWS_SECRET_ACCESS_KEY=your-secret
   AWS_REGION=your-region
   AWS_S3_BUCKET=your-bucket
   ```

3. **Start services with Docker**:

   ```bash
   docker-compose up --build
   ```

4. **Access the API**:
   - API documentation: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

## 🔒 Security Features

- Password hashing with bcrypt
- JWT token authentication
- Role-based access control
- Secure file uploads with type validation
- Temporary S3 URLs for file access

## 🎯 Advanced Features

### Redis Caching

- Response caching with decorators
- Configurable cache expiration
- Support for complex data types

### AWS Integration

- S3 file storage
- Presigned URLs for secure access
- File type validation
- Size limits enforcement

### Database Features

- Complex SQL relationships
- Migration support with Alembic
- Efficient querying with SQLAlchemy

## 🔄 CI/CD Pipeline

### AWS CodeBuild

- Automated builds
- Docker image creation
- ECR integration

### AWS CodeDeploy

- Automated deployments
- Rolling updates
- Environment configuration

## 📈 Scalability Considerations

- Redis caching for performance
- PostgreSQL for data reliability
- Docker for consistent environments
- S3 for scalable file storage
- RBAC for security scaling

## 🛠️ Development Tools

- **FastAPI**: Modern Python web framework
- **Pydantic**: Data validation
- **SQLAlchemy**: ORM
- **Alembic**: Database migrations
- **Docker**: Containerization
- **Redis**: Caching
- **PostgreSQL**: Database
- **AWS S3**: File storage

## 📝 License

MIT License - feel free to use this project for learning or as a starting point for your own applications.
