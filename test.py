from fastapi import FastAPI,HTTPException, status

warehouse = {
    1: {"name": "Apple", "stock": 10},
    2: {"name": "Banana", "stock": 5}
}

app = FastAPI()

@app.post("/buy/{product_id}")
async def popka(product_id: int, count: int):
    if not product_id in warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    elif count > warehouse[product_id]["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough stock"
        )

    warehouse[product_id]["stock"] -= 1
    return {"msg": "Bought!"}
