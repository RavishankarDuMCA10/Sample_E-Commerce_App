from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "iPhone", "price": 999},
    {"id": 2, "name": "MacBook", "price": 1999},
]

@app.get("/")
def home():
    return {"message": "E-Commerce API Running"}

@app.get("/products")
def get_products():
    return products
