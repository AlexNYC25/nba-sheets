# nba-sheets

A FastAPI REST API for NBA player and stats data.

## Requirements

- Python 3.11+

## Setup

```bash
# Create and activate a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running the server

```bash
uvicorn app.main:app --reload
```

The API will be available at <http://localhost:8000>.  
Interactive docs (Swagger UI) are at <http://localhost:8000/docs>.

## Running the tests

```bash
pytest tests/
```

## Project structure

```
nba-sheets/
├── app/
│   ├── main.py          # FastAPI application entry point
│   ├── models/          # ORM / database models (to be added)
│   ├── routers/
│   │   └── players.py   # /players CRUD endpoints
│   └── schemas/
│       └── player.py    # Pydantic request/response schemas
├── tests/
│   └── test_main.py     # API tests
├── requirements.txt
└── README.md
```

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check |
| GET | `/players/` | List all players |
| GET | `/players/{id}` | Get a player by ID |
| POST | `/players/` | Create a new player |
| PUT | `/players/{id}` | Update a player |
| DELETE | `/players/{id}` | Delete a player |