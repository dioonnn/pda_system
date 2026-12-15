from flask import Flask, render_template, request, redirect
from app.tables import Table, MenuItems, load_menu_items
from app.database import *

TABLE_COUNT = 30
tables = {i: Table(i) for i in range (1, TABLE_COUNT + 1)}
drafts = {number: {} for number in tables}
menu = {item.name: item for item in load_menu_items()}


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html", tables=tables.keys())

@app.route("/table/<int:number>")
def table_page(number):
    table = tables[number]
    return render_template("table.html", number=number, table=table)

@app.route("/table/<int:number>/new")
def new_order(number):
    table = tables[number]
    return render_template("new_order.html", number=number, table=table)

def items(category):
    con, cur = get_connection()
    cur.execute("SELECT name, price, course FROM menu WHERE category = ?", (category,))
    rows = cur.fetchall()
    con.close()
    return rows

@app.route("/table/<int:number>/new/<category>")
def show_category(number, category):
    foods =items(category)
    return render_template("show_category.html", number=number, foods=foods)

@app.route("/table/<int:number>/add", methods=["POST"])
def add_food(number):
    name = request.form['name'].strip()
    quantity = int(request.form['quantity'])
    comment = request.form["comment"].strip()
    key = (name, comment)
    if key in drafts[number]:
        drafts[number][key] += quantity
    else:
        drafts[number][key] = quantity
    print(drafts[number])
    return "ok"

@app.route("/table/<int:number>/create")
def create(number):
    order = {}
    for (name, comment), quantity in drafts[number].items():
        price = menu[name].price
        course = menu[name].course
        category = menu[name].category
        order[(name, comment)] =  (price, category, course, comment, quantity)
    ticket = tables[number].create_order(order)
    ticket.print_order()
    drafts[number] = {}
    return redirect(f"/table/{number}")