from fastapi import FastAPI, HTTPException
from models import OrderCreate, OrderUpdate
import crud

app = FastAPI(title="Delivery Orders API", version="2.0.0")

@app.get("/")
def root():
    return {"message": "🚚 Delivery Orders API with MongoDB"}

@app.post("/orders")
def create_order(order: OrderCreate):
    return crud.create_order(order)

@app.get("/orders")
def get_all_orders():
    return crud.read_orders()

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    order = crud.read_single_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.put("/orders/{order_id}")
def update_order(order_id: str, order: OrderUpdate):
    updated_order = crud.update_order(order_id, order)
    if not updated_order:
        raise HTTPException(status_code=404, detail="Order not found or no fields updated")
    return updated_order

@app.delete("/orders/{order_id}")
def delete_order(order_id: str):
    deleted = crud.delete_order(order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": f"Order {order_id} deleted successfully"}
