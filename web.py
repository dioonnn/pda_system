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



@app.route("/table/<int:number>/new/<category>")
def show_category(number, category):
    foods = {item.name: item for item in menu.values() if item.category == "food"}
    return render_template("show_category.html", number=number, foods=foods, category=category)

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

@app.route("/table/<int:number>/new/food/<course>")
def show_course(number, course):
    course_foods = {item.name: item for item in menu.values() if item.category == "food" and item.course == course}
    return render_template("show_course.html", number=number, foods=course_foods, course = course)


@app.route("/table/<int:number>/new/food/cuisine/<cuisine>")
def show_cuisine(number, cuisine):
    cuisine_foods = {item.name: item for item in menu.values() if item.category == "food" and item.cuisine == cuisine }
    return render_template("show_cuisine.html", number=number, foods=cuisine_foods, cuisine=cuisine)

@app.route("/table/<int:number>/new/food/<course>/<cuisine>")
def show_course_cuisine(number, course, cuisine):
    course_cuisine_foods = {item.name: item for item in menu.values() if item.category == "food" and item.cuisine == cuisine and item.course == course}
    return render_template("show_cuisine.html", number=number, foods=course_cuisine_foods, cuisine=cuisine, course=course)


@app.route("/table/<int:number>/new/food/diet/<diet>")
def show_diet(number, diet):
    if diet == "gluten_free":
        foods = {i.name: i  for i in menu.values() if i.category == "food" and i.gluten_free == 1}
    elif diet == "lactose_free":
        foods = {i.name: i for i in menu.values() if i.category == "food" and i.lactose_free == 1}
    elif diet == "keto":
        foods = {i.name: i for i in menu.values() if i.category == "food" and i.special_diet == "keto"}
    elif diet == "vegan": 
        foods = {i.name:i for i in menu.values() if i.category == "food" and i.special_diet == "vegan"}
    elif diet == "vegeterian": 
        foods = {i.name: i  for i in menu.values() if i.category == "food" and i.special_diet == "vegeterian"}
    elif diet == "carnivore":
        foods = {i.name: i for i in menu.values() if i.category == "food" and i.special_diet == "carnivore"}
    return render_template("show_cuisine.html", number=number, foods=foods, diet=diet)