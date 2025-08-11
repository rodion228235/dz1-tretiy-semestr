from fastapi import FastAPI
from routers import calc

app = FastAPI(title="Simple Calculator API")

# Підключаємо маршрути
app.include_router(calc.router)

@app.get("/")
def home():
    return {"message": "Простий калькулятор. Використовуйте /calc"}
