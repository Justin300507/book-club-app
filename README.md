# Book Club App

## Features

- Allows users to create, edit, and delete their reading lists.
- Enables users to create and participate in discussions about books.
- Allows users to rate books and view average ratings.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI |
| Database | SQLite |
| Frontend | React + Vite |
| Auth | JWT Bearer tokens |

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend)

### Backend

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload
```

API available at: `http://localhost:8000`
Interactive docs: `http://localhost:8000/docs`

### Frontend

```bash
npm install
npm run dev
```

Frontend at: `http://localhost:5173`

### Docker

```bash
docker build -t book_club_app .
docker run -p 8000:8000 book_club_app
```

## API Reference

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/auth/signup` | Signup |
| `POST` | `/auth/register` | Signup |
| `POST` | `/auth/login` | Login |
| `GET` | `/auth/me` | Me |
| `POST` | `/auth/logout` | Logout |
| `GET` | `/discussions` | Get Discussions |
| `GET` | `/discussions/{id}` | Get Discussion |
| `POST` | `/discussions` | Create Discussion |
| `PUT` | `/discussions/{id}` | Update Discussion |
| `DELETE` | `/discussions/{id}` | Delete Discussion |
| `GET` | `/reading_lists` | Get Reading Lists |
| `GET` | `/reading_lists/{id}` | Get Reading List |
| `POST` | `/reading_lists` | Create Reading List |
| `PUT` | `/reading_lists/{id}` | Update Reading List |
| `DELETE` | `/reading_lists/{id}` | Delete Reading List |
| `POST` | `/seed` | Seed Database |
| `GET` | `/stats/summary` | Get Stats Summary |
| `GET` | `/stats/summary` | Get Stats Summary |
| `GET` | `/users` | Get Users |
| `GET` | `/users/{id}` | Get User |


## Database Schema

3 table(s): Discussion, ReadingList, User

See [ARCHITECTURE.md](ARCHITECTURE.md) for full ER diagram.

## Project Structure

```
app/
├── main.py          # FastAPI entry point
├── database.py      # DB connection & session
├── models/          # SQLAlchemy ORM models
├── schemas/         # Pydantic request/response schemas
├── routes/          # API route handlers
├── services/        # Business logic
└── requirements.txt
src/                 # React frontend
```
