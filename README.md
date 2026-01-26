# Employee Management REST API

This project is a simple REST API built using Django and Django REST Framework.
It allows managing employees in a company with basic CRUD operations and
JWT-based authentication.

This project was created as part of a backend assignment.

---

## Features

- Create, read, update, and delete employees
- JWT-based authentication
- Only authenticated users can access the API
- Filter employees by department and role
- Pagination support
- Automated API tests
- Clean and simple project structure

---

## Tech Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite (development database)
- Postman (for API testing)

---

## Employee Model

Each employee has the following fields:

- `id` (auto-generated)
- `name` (required)
- `email` (required, unique)
- `department` (optional)
- `role` (optional)
- `date_joined` (auto-generated)

---

## Authentication

- The API uses JWT (JSON Web Token) authentication.

### Token Endpoints

- Get access and refresh token  


### Authentication Flow

1. User sends username and password to `/api/token/`
2. API returns an access token and a refresh token.
3. Access token is sent with every request in the header.
4. If the access token expires, a new one can be generated using the refresh token.

- All employee-related endpoints require authentication.

---

## API Endpoints

1. Create employee  
- POST /api/employee/

2. List employees  
- GET /api/employee/

3. Retrieve single employee  
- GET /api/employee/{id}/

4. Update employee  
- PUT /api/employee/{id}/

5. Delete employee  
- DELETE /api/employee/{id}/

---

## Filtering

- Employees can be filtered using query parameters.

- Filtering is implemented using `django-filter`.

---

## Pagination

- Pagination is enabled globally.

- This limits the number of results returned per request.

---

## Running the Project Locally

### 1. Clone the repository
- git clone <repository-url>
- cd employee-management-api 

### 2. Create and activate virtual environment
- python -m venv venv
- source venv/bin/activate

### 3. Install dependencies
- pip install -r requirements.txt

### 4. Apply migrations
- python manage.py makemigrations
- python manage.py migrate

### 5. Create a superuser
- python manage.py createsuperuser

### 6. Run the server
- python manage.py runserver

---

## Testing the API

### 1. Using Postman

1. Get JWT token from /api/token/

2. Copy the access token

3. In Postman, go to Authorization tab:

- Type: Bearer Token

- Token: <access_token>

4. Call employee endpoints

#### Unauthenticated requests will return 401 Unauthorized.

--- 

### 2. Running Automated Tests

- python manage.py test employee


Tests include:

- Authentication enforcement

- Employee creation

- Duplicate email validation

- Invalid employee ID handling

- Employee deletion

---

## Notes

- Session authentication is enabled for the Django browsable API (useful in development)

- JWT authentication is used for API clients like Postman

- Token expiration is configured for security

---

## Summary

This project demonstrates a clean and simple REST API using Django REST Framework,
with proper authentication, validation, filtering, pagination, and testing.
