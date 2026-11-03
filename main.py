from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi
from api.handlers import router

app = FastAPI(title="ЮГ БЕТОН — REST API", version="4.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(router)

# Настройка Swagger (добавляем поддержку куки)
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="ЮГ БЕТОН — REST API",
        version="4.0.0",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "cookieAuth": {
            "type": "apiKey",
            "in": "cookie",
            "name": "session_id"
        }
    }
    # Применяем безопасность ко всем методам
    openapi_schema["security"] = [{"cookieAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)