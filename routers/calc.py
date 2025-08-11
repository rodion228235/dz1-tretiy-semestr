from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/calc")
def calculate(operation: str, a: float, b: float):
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    else:
        return JSONResponse(
            content={"error": "Невідома операція. Використовуйте '+' або '-'."},
            status_code=400
        )

    return {"operation": operation, "a": a, "b": b, "result": result}
