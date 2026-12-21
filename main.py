from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
app = FastAPI()
class Product(BaseModel):
    title: str
    price: float
    quantity: int
conn = sqlite3.connect("inventory.db")
conn.execute("""CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    price REAL,
    quantity INTEGER
)""")
conn.commit()
conn.close()
@app.post("/products", status_code=201)
def add_product(p: Product):
    conn = sqlite3.connect("inventory.db")
    conn.execute(
        "INSERT INTO products(title, price, quantity) VALUES (?, ?, ?)",
        (p.title, p.price, p.quantity)
    )
    conn.commit()
    conn.close()
    return {"message": "Product added successfully"}
@app.get("/products")
def get_products():
    conn = sqlite3.connect("inventory.db")
    conn.row_factory = sqlite3.Row
    data = conn.execute("SELECT * FROM products").fetchall()
    conn.close()
    return [dict(row) for row in data]