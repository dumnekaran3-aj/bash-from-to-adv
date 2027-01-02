from functools import wraps
from flask import Flask, jsonify, request

app = Flask(__name__)

ORDERS = {
    101: {"owner_id": 1, "item": "Laptop"},
    102: {"owner_id": 2, "item": "Keyboard"},
}

def get_current_user_id():
    user_id = request.headers.get("X-User-Id")
    return int(user_id) if user_id and user_id.isdigit() else None

def require_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if get_current_user_id() is None:
            return jsonify({"error": "Unauthorized"}), 401
        return fn(*args, **kwargs)
    return wrapper

@app.route("/orders/<int:order_id>")
@require_auth
def get_order(order_id):
    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "Not found"}), 404
    if order["owner_id"] != get_current_user_id():
        return jsonify({"error": "Forbidden"}), 403
    return jsonify({"id": order_id, "item": order["item"]})

if __name__ == "__main__":
    app.run(port=5000)
