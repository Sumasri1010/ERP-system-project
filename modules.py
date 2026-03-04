from flask import Blueprint, request, jsonify
from database.db import get_connection

hr_routes = Blueprint("hr", __name__)

@hr_routes.route("/add_employee", methods=["POST"])
def add_employee():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO employees(name, position, salary) VALUES (%s,%s,%s)"
    cursor.execute(sql,(data["name"],data["position"],data["salary"]))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message":"Employee Added"})

from flask import Blueprint, request, jsonify
from database.db import get_connection

inventory_routes = Blueprint("inventory", __name__)

@inventory_routes.route("/add_product", methods=["POST"])
def add_product():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO products(name, quantity, price) VALUES (%s,%s,%s)"
    cursor.execute(sql,(data["name"],data["quantity"],data["price"]))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message":"Product Added"})

from flask import Blueprint, request, jsonify
from database.db import get_connection

sales_routes = Blueprint("sales", __name__)

@sales_routes.route("/create_order", methods=["POST"])
def create_order():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO orders(product_id, quantity) VALUES (%s,%s)"
    cursor.execute(sql,(data["product_id"],data["quantity"]))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message":"Order Created"})

from flask import Blueprint, request, jsonify
from database.db import get_connection

accounting_routes = Blueprint("accounting", __name__)

@accounting_routes.route("/add_transaction", methods=["POST"])
def add_transaction():
    data = request.json
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO transactions(type, amount) VALUES (%s,%s)"
    cursor.execute(sql,(data["type"],data["amount"]))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message":"Transaction Recorded"})

from flask import Blueprint, jsonify
from database.db import get_connection

reports_routes = Blueprint("reports", __name__)

@reports_routes.route("/sales_report")
def sales_report():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM orders")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)