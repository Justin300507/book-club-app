# Architecture — Book Club App

## ER Diagram

```
┌─────────────────────┐
│ Discussion          │
├─────────────────────┤
│ id         Integer ││
│ reading_list_id Integ│
│ content    Text    ││
└─────────────────────┘

┌─────────────────────┐
│ ReadingList         │
├─────────────────────┤
│ id         Integer ││
│ user_id    Integer ││
│ book_title String  ││
│ book_author String  ││
└─────────────────────┘

┌─────────────────────┐
│ User                │
├─────────────────────┤
│ id         Integer ││
│ username   String  ││
│ hashed_password Strin│
│ reading_lists String │
└─────────────────────┘

```

## Backend Architecture

```
FastAPI Application
├── Routing Layer (app/routes/)     → HTTP request handling
├── Service Layer (app/services/)   → Business logic
├── Model Layer (app/models/)       → Database ORM (SQLAlchemy)
├── Schema Layer (app/schemas/)     → Validation (Pydantic v2)
└── Database (app/database.py)      → Session management (SQLite)
```

## Design Patterns

- **Repository pattern**: services own DB queries, routes own HTTP logic
- **Dependency injection**: `get_db` session injected via FastAPI `Depends()`
- **Schema separation**: ORM models never exposed directly; Pydantic schemas serialize responses
- **JWT auth**: Bearer tokens validated via `oauth2_scheme` dependency
