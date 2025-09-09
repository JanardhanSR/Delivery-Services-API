from database import orders_collection
from bson import ObjectId
from utils import write_log

def create_order(order_data):
    order = {
        "customer_name": order_data.customer_name,
        "address": order_data.address,
        "phone": order_data.phone,
        "item": order_data.item,
        "quantity": order_data.quantity,
        "price": order_data.price,
        "status": "Pending"
    }
    result = orders_collection.insert_one(order)
    order["_id"] = str(result.inserted_id)
    write_log("CREATE", f"Order {order['_id']} created")
    return order

def read_orders():
    orders = list(orders_collection.find())
    for order in orders:
        order["_id"] = str(order["_id"])
    return orders

def read_single_order(order_id: str):
    order = orders_collection.find_one({"_id": ObjectId(order_id)})
    if order:
        order["_id"] = str(order["_id"])
    return order

def update_order(order_id: str, order_data):
    update_fields = {}
    if order_data.status:
        update_fields["status"] = order_data.status
    if order_data.quantity:
        update_fields["quantity"] = order_data.quantity
    if order_data.price:
        update_fields["price"] = order_data.price

    if not update_fields:
        return None

    result = orders_collection.find_one_and_update(
        {"_id": ObjectId(order_id)},
        {"$set": update_fields},
        return_document=True
    )

    if result:
        result["_id"] = str(result["_id"])
        write_log("UPDATE", f"Order {order_id} updated")
    return result

def delete_order(order_id: str):
    result = orders_collection.delete_one({"_id": ObjectId(order_id)})
    if result.deleted_count:
        write_log("DELETE", f"Order {order_id} deleted")
        return True
    return False
