from app.database import get_connection

from csv import *

def get_food_by_name(question: str, cur):
    name = input(question).strip().lower()
    cur.execute("SELECT id FROM menu where name = ?", (name,))
    result = cur.fetchone()

    return  result, name

def yes_no_input(question: str):
    """
    Converts yes and no question to 1 and 0
    param: takes a str yes or no

    returns 1 for yes and 0 for no
        
    """
    while True:

        answer = input(question).strip().lower()
        if answer in ["yes", "no"]:
            return 1 if answer == "yes" else  0
        else:
            print("Please answer in with: 'yes' or 'no ")


def validate_name():
        while True:
            name = input("Name: ").strip().lower()
            if name.replace(" ", "").isalpha():
                break
            else:
                print("the name should contain only letters")
        return name

def validate_price():
    while True:
        price = input("Price: ").strip()
        try:
            price = round(float(price), 2)
            if price < 0:
                raise ValueError("Price cannot be negative.")
            break
        except ValueError:
            print("Price should consist of numbers")
    return price


def validate_category():
    while True: 
        category = input("1: food\n2: drink\n\nchoose 1 or 2: ")
        if category in ("1", "2"):
            if category == "1":
                category = "food"
            else:
                category = "drinks"

            break
        
        else:
            print("choose between 1 OR 2\n\n")
    return category

def validate_special_diet():
    special_diet_list = ["vegan", "vegeterian", "keto", "carnivore", ""]
    while True:
        special_diet = input("Choose one:\n1. vegan\n2. vegeterian\n3. keto\n4. carnivore\n5. none of the above\n\nCHOOSE A NUMBER BETWEEN 1 AND 5: ")
        if special_diet in ("1", "2", "3", "4", "5"):
            special_diet = special_diet_list[int(special_diet) - 1]
            if special_diet == "": special_diet = None

            break
    return special_diet

def validate_gluten_free():
    gluten_free = yes_no_input("gluten free? (yes/no)\n")
    return gluten_free
    
def validate_lactose_free():
    lactose_free = yes_no_input("lactose_free? (yes/no)\n")
    return lactose_free

def validate_availability():
    val_lst = ["high", "low", "unavailable"]
    while True:
        print("""
            1. high\n
            2. low\n
            3. unavailable\n
        """)

        availability = input("Choose between 1-3: ")
        try:
            availability = int(availability)
        except ValueError:
            print("choose between a whole number")
        else:
            if availability in range(1,4):
                availability = val_lst[availability - 1]
                break
            else:
                print("choose between 1-3")

    return availability

def validate_course():
    while True:
        answer = input("1. appetizer\n2. main\n3. dessert\n choose between 1-3")
        try:
            number = int(answer)
        except ValueError:
            print("answer should be a whole number")
        else:
            if number in range(1, 4):
                if number == 1:
                    return "appetizer"
                elif number == 2:
                    return "main"
                else:
                    return "dessert"
            else:
                print("number should be between 1-3")

def validate_cuisine():
    while True:
        cuisine = input("please type the cuisine of the dish")
        if cuisine.replace(" ", "").isalpha():
            return cuisine
        else:
            print("please dont include numbers")



def add_food():
    """
    Adds a new food item in the menu
    Prompts user for input and inserts into database
    """


        


    def get_inputs():
        """
        Helper function that is used to handle all the inputs correctly

        Returrns a tuple with the information about the food
        """

        name = validate_name()
        price = validate_price()
        category = validate_category()
        special_diet = validate_special_diet()
        gluten_free = validate_gluten_free()
        lactose_free = validate_lactose_free()
        availability = validate_availability()

        course = None
        cuisine = None
        if category == "food":
            course = validate_course()
            cuisine = validate_cuisine()


        return name, price, category, cuisine, course,  special_diet, gluten_free, lactose_free, availability


    values = get_inputs()

    con, cur = get_connection()

    cur.execute("""
    INSERT INTO menu (name, price, category, cuisine, course, special_diet, gluten_free, lactose_free, availability)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,values )


    con.commit()
    con.close()
    
    print(f"{values[0]} added to the menu successfully!")

def import_from_csv():
    with open("tests/test_ingredients.csv", newline='') as csvfile:
        extract_dict = {}
        reader = DictReader(csvfile)
        for row in reader:
            extract_dict[row["name"]] = {
                "price" : row["price"],
                "category" : row["category"],
                "cuisine" : row["cuisine"],
                "course" : row["course"],
                "special_diet" : row["special_diet"],
                "gluten_free" : row["gluten_free"],
                "lactose_free": row["lactose_free"],
                "availability": row["availability"],
                "ingredients": tuple(row["ingredients"].split("|"))

            }
    
    con, cur = get_connection()

    for food, details in extract_dict.items():
        cur.execute("""
            INSERT INTO menu (name, price, category, cuisine, course, special_diet, gluten_free, lactose_free, availability)
            VALUES (?, ?, ?, ?, ? ,?, ?, ?, ?)
        """, (food, details["price"], details["category"], details["cuisine"] or None, details["course"] or None, details["special_diet"] if details["special_diet"] else None, details["gluten_free"], details["lactose_free"], details["availability"],))

        cur.execute("SELECT id from menu WHERE name = ?", (food,))
        food_id = cur.fetchone()[0]

        ingredients = details['ingredients']
        for ingr in ingredients:
            cur.execute("""
                INSERT OR IGNORE INTO ingredients (name)
                VALUES (?)
            """, (ingr,))

            cur.execute("SELECT id FROM ingredients WHERE name = ?", (ingr,))
            ingr_id = cur.fetchone()[0]

            cur.execute("""
                INSERT INTO food_ingredients (food_id, ingredient_id)
                VALUES (?, ?)
            """, (food_id, ingr_id,))
    
    con.commit()
    con.close()


            



def remove_food():
    """
    
    """
    
    con, cur = get_connection()
    while True:
        id, name = get_food_by_name("type the name of the food you want to delete: ", cur)
        if id is None:
            print("Food not found\n\n")
        else:
            cur.execute("DELETE FROM menu WHERE id = ?", id)
            con.commit()
            con.close()

            print(f"{name.capitalize()} was deleted successfully!")
            break

        


def update_food():
    con, cur = get_connection()
    validators = {
        "name": validate_name,
        "price": validate_price,
        "category": validate_category,
        "cuisine": validate_cuisine,
        "course": validate_course,
        "special_diet": validate_special_diet,
        "gluten_free": validate_gluten_free,
        "lactose_free": validate_lactose_free,
        "availability": validate_availability
    }   

    menu_columns = [
            "name",
            "price",
            "category",
            "cuisine",
            "course",
            "special_diet",
            "gluten_free",
            "lactose_free",
            "availability",
        ]

    while True:

        id, name = get_food_by_name("type the name of the food you want to update: ", cur)
        if id is None:
            print("Food not found.")
        else:
            while True:
                answer = input("""
                choose what you want to change: pick 1-10\n
                1. name\n
                2. price\n
                3. category\n
                4. cuisine\n
                5. course\n
                6. special diet\n
                7. gluten free\n
                8. lactose free\n
                9. availability\n
                10. exit edit\n
                
                """)


                try: 
                    answer = int(answer)
                except ValueError:
                    print("number must be whole")
                else:
                    if answer in range(1, 11):
                        if answer == 10:
                            break
                        else:
                            column_to_change = menu_columns[answer - 1]
                            new_value = validators[column_to_change]()
                            con.execute(f"UPDATE menu SET {column_to_change} = ? WHERE id = ?", (new_value, id[0]))
            con.commit()
            con.close()
            break

def filtered_search():
    con, cur = get_connection()
    columns = [
        "name",
        "price",
        "category",
        "cuisine",
        "course",
        "special_diet",
        "gluten_free",
        "lactose_free",
        "availability",
    ]

    while True:
        answer = input("""choose the filter to search by:\n 
        1. name\n 
        2. price\n
        3. category\n
        4. cuisine\n
        5. course\n
        6. special_diet\n 
        7. gluten free\n 
        8. lactose free\n 
        9. availability\n 
        10. exit search\n-->""")

        try: 
            number = int(answer)
        except ValueError:
            print("please type in a number")
        else:
            if number in range(1, 11):
                if number == 10:
                    break
                else:
                    column = columns[number - 1]

                    validators = {
                        "name": validate_name,
                        "price": lambda:(validate_price(), validate_price()),
                        "category": validate_category,
                        "cuisine" : validate_cuisine,
                        "course" : validate_course,
                        "special_diet": validate_special_diet,
                        "gluten_free": lambda: 1,
                        "lactose_free": lambda: 1,
                        "availability": validate_availability
                    }

                    
                    if column == "price":
                        price_range = validators['price']()
                        cur.execute(f"SELECT * FROM menu WHERE price BETWEEN ? AND ?", price_range)
                    else:
                        search_term = validators[column]()
                        cur.execute(f" SELECT * FROM menu WHERE {column} = ?", (search_term,))
                    
                    results = cur.fetchall()

                    for row in results:
                        print(f'Name: {row[1]}, Price: {row[2]}, Category: {row[3]}')


            else:
                print("number should be between 1-10")
        

    

if __name__ == "__main__":
    add_food()