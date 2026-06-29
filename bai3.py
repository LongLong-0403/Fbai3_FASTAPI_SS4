from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_product(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )
    result = []

    for i in products:
        if keyword and keyword.lower() not in i["name"].lower():
            continue

        if max_price is not None and i["price"] > max_price:
            continue

        result.append(i)

    return result