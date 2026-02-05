# Address Book API

A fully asynchronous FastAPI address book application with geolocation support. Users can create, update, and delete addresses with coordinates, and search for addresses within a specific distance.

## Project Structure

```
address-book-api/
├── app/
│   ├── models/         # SQLAlchemy models
│   ├── schemas/        # Pydantic schemas
│   ├── repositories/   # Database operations
│   ├── services/       # Business logic
│   ├── routers/        # API endpoints
│   ├── config.py       # Application settings
│   ├── database.py     # Database connection
│   └── main.py         # FastAPI application
├── alembic/            # Database migrations
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## API Endpoints

### Users
- `POST /users` - Create a new user
- `GET /users` - List all users
- `GET /users/{id}` - Get user by ID
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user

### Addresses
- `POST /addresses` - Create a new address
- `GET /addresses` - List all addresses
- `GET /addresses/{id}` - Get address by ID
- `GET /addresses/user/{user_id}` - Get addresses for a user
- `GET /addresses/search?latitude={lat}&longitude={lon}&distance_km={dist}` - Search addresses within distance
- `PUT /addresses/{id}` - Update address
- `DELETE /addresses/{id}` - Delete address

## Setup and Execution

### Option 1: Using Docker 

1. **Build and run the application:**
```bash
docker-compose up --build
```

2. **Access the API:**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

3. **Stop the application:**
```bash
docker-compose down
```

4. **Docker Volumes:**
   The application uses Docker volumes to persist data:
   - `./addressbook.db`: Database file
   - `./logs`: Application log files

   Log files will be automatically created in the `logs/` directory on your host machine.

### Option 2: Local Development

1. **Create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run database migrations:**
```bash
alembic upgrade head
```

4. **Start the application:**
```bash
uvicorn app.main:app --reload
```

5. **Access the API:**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Logging

The application includes comprehensive logging at all layers:

### Log Levels
- **INFO**: Application startup/shutdown, service operations (create, update, delete)
- **WARNING**: Validation failures, not found errors
- **DEBUG**: Database queries, detailed operation tracking
- **ERROR**: Server errors and exceptions

### Configuration

Set log levels in your `.env` file:

```env
# Available levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL=INFO
SQL_LOG_LEVEL=WARNING
```

### Log Files

Logs are automatically created in the `logs/` directory:

- **`logs/app.log`**: All application logs
- **`logs/error.log`**: Error level logs only

### Console Output

All logs are also displayed in the console with timestamps and log levels for real-time monitoring.

### Example Log Output

```
2026-02-05 09:30:15 - app.main - INFO - Starting application...
2026-02-05 09:30:15 - app.main - INFO - Initializing database tables...
2026-02-05 09:30:15 - app.main - INFO - Database initialization completed
2026-02-05 09:30:15 - app.services.user - INFO - Attempting to create user with email: john@example.com
2026-02-05 09:30:15 - app.services.user - INFO - User created successfully with id: 1, email: john@example.com
```

## Example Usage

### 1. Create a User

```bash
curl -X POST "http://localhost:8000/users" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com"
  }'
```

### 2. Create an Address

```bash
curl -X POST "http://localhost:8000/addresses" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "street": "123 Main St",
    "city": "New York",
    "state": "NY",
    "zip_code": "10001",
    "country": "USA",
    "latitude": 40.7128,
    "longitude": -74.0060
  }'
```

### 3. Search Addresses by Distance

```bash
curl -X GET "http://localhost:8000/addresses/search?latitude=40.7128&longitude=-74.0060&distance_km=10"
```

### 4. Get All Users

```bash
curl -X GET "http://localhost:8000/users"
```

### 5. Update an Address

```bash
curl -X PUT "http://localhost:8000/addresses/1" \
  -H "Content-Type: application/json" \
  -d '{
    "street": "456 Broadway",
    "city": "New York"
  }'
```

### 6. Delete a User

```bash
curl -X DELETE "http://localhost:8000/users/1"
```

## Database Migrations

### Create a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations:
```bash
alembic upgrade head
```

### Rollback migration:
```bash
alembic downgrade -1
```

## Technical Stack

- **FastAPI**: Modern, fast web framework
- **SQLAlchemy 2.0**: Async ORM
- **aiosqlite**: Async SQLite driver
- **Alembic**: Database migration tool
- **Pydantic**: Data validation
- **Uvicorn**: ASGI server

## Architecture

The application follows the **Router-Service-Repository** pattern:

1. **Routers** (`app/routers/`): Handle HTTP requests, validation, and responses
2. **Services** (`app/services/`): Contain business logic and orchestration
3. **Repositories** (`app/repositories/`): Manage database operations
4. **Models** (`app/models/`): SQLAlchemy ORM models
5. **Schemas** (`app/schemas/`): Pydantic models for validation

## Distance Calculation

Addresses are searched using the **Haversine formula**, which calculates the great-circle distance between two points on Earth given their latitude and longitude coordinates.

## License

This project is created as an assignment demonstrating FastAPI skills.
