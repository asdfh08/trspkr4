from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

# Кастомные исключения
class CustomExceptionA(Exception):
    def __init__(self, message: str = "Condition not met"):
        self.message = message
        self.status_code = 400

class CustomExceptionB(Exception):
    def __init__(self, message: str = "Resource not found"):
        self.message = message
        self.status_code = 404

# Модель ответа об ошибке
class ErrorResponse(BaseModel):
    error: str
    detail: str

# Обработчики исключений
@app.exception_handler(CustomExceptionA)
async def handle_exception_a(request: Request, exc: CustomExceptionA):
    print(f"[LOG] CustomExceptionA: {exc.message}")
    return JSONResponse(status_code=exc.status_code,
        content={"error": "CustomExceptionA", "detail": exc.message})

@app.exception_handler(CustomExceptionB)
async def handle_exception_b(request: Request, exc: CustomExceptionB):
    print(f"[LOG] CustomExceptionB: {exc.message}")
    return JSONResponse(status_code=exc.status_code,
        content={"error": "CustomExceptionB", "detail": exc.message})

# Эндпоинты
items_db = {1: "Sword", 2: "Shield"}

@app.get("/check/{value}")
def check_value(value: int):
    if value <= 0:
        raise CustomExceptionA(message=f"Value {value} must be positive")
    return {"value": value, "status": "ok"}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items_db:
        raise CustomExceptionB(message=f"Item with id={item_id} not found")
    return {"id": item_id, "name": items_db[item_id]}
