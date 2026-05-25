# Expense Tracker API
A secure REST API built with fastapi and postgresql featuring jwt authentication.

## Features
- JWT authntication with hashed passwords
- Owner based access control 
- Create, read,update,delete expenses
- PostgreSql database with sqlalchemy ORM
- Pydantic validation
## Tech Stack
- FastAPI
- PostgreSQL
- SQLALchemy
- python-jose (JWT)
- passlib (bcrypt)
- Python 3.14
## Endpoints
 ### AUTH 
 - POST / register - create account
 - POST / login - get access token
 ### Expenses
 - POST / expenses - create expense
 - GET / expenses/{id} - get expense
 - PUT / expenses/{id} - update expenses
 - DELETE / expenses/{id} - delete expenses