# AI Chat System with Authentication & Database

This is a production-grade AI chat backend system built with FastAPI, JWT Authentication, and Google Gemini LLM integration.

## Features
- **JWT Authentication**: Secure signup and login with hashed passwords (bcrypt).
- **AI Chat**: Protected chat endpoint that interacts with Gemini AI.
- **Chat History**: Persists all user interactions in a database.
- **Production-Ready**: Uses environment variables and structured project layout.

## Project Structure
```
chat_ai_project/
 ├── app/
 │    ├── main.py (Entry point)
 │    ├── database.py (SQLAlchemy setup)
 │    ├── models.py (DB Tables)
 │    ├── schemas.py (Pydantic models)
 │    ├── auth.py (JWT logic)
 │    ├── routes/
 │    │     ├── auth_routes.py
 │    │     ├── chat_routes.py
 │    ├── services/
 │    │     ├── llm_service.py (Gemini integration)
 │    ├── core/
 │          ├── config.py (Settings management)
 ├── .env (Environment variables)
 ├── requirements.txt
 └── README.md
```

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**:
   Update `.env` with your `GEMINI_API_KEY` and `SECRET_KEY`.

3. **Run the Application**:
   ```bash
   uvicorn app.main:app --reload
   ```

4. **API Documentation**:
   Visit `http://127.0.0.1:8000/docs` to see the interactive Swagger UI.

## Testing
- **Signup**: `POST /signup` with `name`, `email`, `password`.
- **Login**: `POST /login` to receive a JWT token.
- **Chat**: `POST /chat` (Authenticated) with a `prompt`.
- **History**: `GET /history` (Authenticated) to see your previous chats.
