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
## Environment Configuration

Create a `.env` file using `.env.example` as a reference.

Required environment variables:
- DATABASE_URL
- SECRET_KEY
- ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES

Never commit real passwords, database credentials, or secret keys.
Never commit real passwords, database credentials, or secret keys.
## Test Login Instructions

1. Open the Swagger UI: https://tomato-live-htxp.onrender.com/docs
2. Register a test user using `/auth/register`.
3. Login using `/auth/login`.
4. Copy the returned access token for authorized API requests.

Use your own test account. Never publish real passwords or JWT tokens.
Feature Status

## Feature Status

| Feature | Status |
|---|---|
| User Registration | Completed |
| User Login | Completed |
| Password Hashing | Completed |
| JWT Authentication | Completed |
| Order Creation | Implemented |
| Order Status Updates | Implemented |
| Rider Location Update API | Implemented |
| Continuous GPS Tracking | Not Implemented |
| PostgreSQL Integration | Completed |
| Swagger Documentation | Completed |
| Automated Tests | 2 tests passed |

 ## AI Usage Log

AI assistance (ChatGPT) was used for:

- Understanding project architecture.
- Debugging Python and FastAPI errors.
- Guidance on API implementation.
- Documentation preparation.
- Deployment troubleshooting.

All project implementation and testing were reviewed during development.
