# Cafe API Service ☕

## Description

This project is a RESTful API built with FastAPI that allows users to manage cafe data.

It supports full CRUD operations (Create, Read, Update, Delete) and uses a JSON file as a simple database.

---

## Features

* Get all cafes
* Get a cafe by ID
* Add a new cafe
* Update an existing cafe
* Delete a cafe
* Search cafes by location
* Data validation using Pydantic
* Tested with Swagger UI and Postman

---

## Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic
* JSON

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/cafe-api-service.git
cd cafe-api-service
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Open in browser:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Get all cafes

```
GET /cafes
```

### Get cafe by ID

```
GET /cafes/{cafe_id}
```

### Search cafes by location

```
GET /cafes/search?location=Istanbul
```

### Create a new cafe

```
POST /cafes
```

### Update a cafe

```
PUT /cafes/{cafe_id}
```

### Delete a cafe

```
DELETE /cafes/{cafe_id}
```

---

## Example Request (POST)

```json
{
  "name": "Cafe Luna",
  "location": "Copenhagen",
  "has_wifi": true,
  "coffee_price": 60
}
```

---

## Notes

* This project uses a JSON file instead of a real database for simplicity.
* Designed for learning backend fundamentals.

---

## Future Improvements

* Replace JSON with a real database (SQLite/PostgreSQL)
* Add authentication
* Deploy the API

