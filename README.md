# Coin_API

A Flask-based REST API for accessing cryptocurrency data from a PostgreSQL database, with Swagger documentation and CORS support.

## Features

- List all cryptocurrencies and their details
- Get price for a specific cryptocurrency by name or symbol
- Swagger UI for interactive API documentation (`/swagger/`)
- CORS enabled for cross-origin requests

## Project Structure

```
Coin_API/
├── coin_gecko_flask.py        # Main Flask REST API application
├── coin_gecko_service.py      # Service layer for database operations
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables for DB connection
```

## Setup Instructions

### 1. Clone the repository

```sh
git clone <repo-url>
cd Coin_API
```

### 2. Create and activate a virtual environment

```sh
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```sh
pip install -r requirements.txt
```

### 4. Configure environment variables

Edit `.env` with your PostgreSQL credentials:

```
DB_HOSTNAME=localhost
DB_NAME=Coin_Gecko_Scrape
DB_USERNAME=postgres
DB_PASSWORD=yourpassword
DB_PORT=5433
```

### 5. Set up the database

Create a PostgreSQL database and table named `coin_data` with columns: `name`, `symbol`, `price`.

### 6. Run the API server

```sh
python coin_gecko_flask.py
```

The server runs on port `5001` by default.

## API Endpoints

- **List all coins**  
  `GET /api/coins/`  
  Returns a list of all cryptocurrencies.

- **Get price by name or symbol**  
  `GET /api/coins/price?name=BTC`  
  Returns price and details for the specified cryptocurrency.

## Swagger Documentation

Visit [http://localhost:5001/swagger/](http://localhost:5001/swagger/) for interactive API docs.

## Notes

- The database table should be named `coin_data` with columns: `name`, `symbol`, `price`.
- The service layer uses `psycopg2` for PostgreSQL access.
- CORS is enabled for all routes.

---
