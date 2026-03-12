from app.core.config import settings
print("Settings loaded successfully")
print(f"DATABASE_URL: {settings.DATABASE_URL}")
try:
    from app.services.llm_service import llm_service
    print("LLM Service loaded successfully")
except Exception as e:
    print(f"LLM Service failed: {e}")

try:
    from app import auth
    print("Auth module loaded successfully")
except Exception as e:
    print(f"Auth module failed: {e}")

try:
    from app.main import app
    print("FastAPI app loaded successfully")
except Exception as e:
    print(f"FastAPI app failed: {e}")
    import traceback
    traceback.print_exc()
