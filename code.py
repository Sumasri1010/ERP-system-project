DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "erp_db"
}



import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        database=DB_CONFIG["database"]
    )


from flask import Flask, render_template
from modules.hr import hr_routes
from modules.inventory import inventory_routes
from modules.sales import sales_routes
from modules.accounting import accounting_routes
from modules.reports import reports_routes

app = Flask(__name__)

app.register_blueprint(hr_routes)
app.register_blueprint(inventory_routes)
app.register_blueprint(sales_routes)
app.register_blueprint(accounting_routes)
app.register_blueprint(reports_routes)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)