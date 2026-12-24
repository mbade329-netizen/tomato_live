# Tomato Live
## Order Dispatch and Live Tracking Backend

Tomato Live is a backend application developed using Python, FastAPI, and PostgreSQL. It manages user authentication, order creation, order dispatch, and rider live location tracking.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Pydantic
- Pytest

## Features
- User Registration
- User Login
- Password Hashing
- JWT Token Authentication
- Order Creation
- Order Dispatch
- Rider Location Update
- Live Order Tracking
- PostgreSQL Database Integration

## API Documentation
Run the application and open:

http://127.0.0.1:8000/docs

## Run Locally

1. Install dependencies:

   pip install -r requirements.txt

2. Configure environment variables in `.env`.

3. Start the server:

   python -m uvicorn app.main:app --reload

## Run Tests

   python -m pytest -v

## Project Status

Core backend APIs and database integration implemented successfully. API testing completed, with all current tests passing.
## Screenshots

### Swagger UI - API Documentation
![Swagger UI](screenshots/swagger_ui_3.png)

![Swagger UI](screenshots/Swagger_ui_4.png)
