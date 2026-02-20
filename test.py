# Реализуйте простую систему управления товарами.
#
# Модель SProduct (name str , price int).
#
# Эндпоинт POST /products: возвращает созданный товар и статус 201 (Created).
#
# Эндпоинт GET /products: возвращает список (пустой) и статус 200 (OK). Использование status.HTTP_200_OK делает код понятнее, хотя это и дефолтное значение.
#
# Задача:
# Напишите оба эндпоинта, явно прописав status_code через константы модуля status.

from fastapi import FastAPI, status
from pydantic import BaseModel

class SProduct(BaseModel):
    name: str
    price: int

app = FastAPI()
products = []

@app.post("/products", status_code=status.HTTP_201_CREATED)
def aboba(product: SProduct):
    return product

@app.get("/products", status_code=status.HTTP_200_OK)
def aaa():
    return products
