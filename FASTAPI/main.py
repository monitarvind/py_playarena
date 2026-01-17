from fastapi import FastAPI
from models import Product
from database import session

app = FastAPI()

@app.get("/")
def welcome():
    return "Welcome to FastAPI"

products = [ 
    Product(id=1, name="Product 1", price=100),
    Product(id=2, name="Product 2", price=200),
    Product(id=3, name="Product 3", price=300),
    ]

# GET Request to get all products
@app.get("/products")
def get_products():
    #db_connection
    db = session()
    #query to get all products
    db.query()
    return products

# GET Request to get a product by id
@app.get("/product/{id}")
def get_product(id: int):
    for product in products:
        if product.id == id:
            return product
    return {"error": "Product not found"}
    
@app.post("/product")
def create_product(product: Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return f"Product Added Successfully: {product}"
    return {"error": "Product not found"}

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return f"Product Deleted Successfully: {id}"
    return {"error": "Product not found"}
