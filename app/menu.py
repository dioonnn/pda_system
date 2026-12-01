from app.database import get_connection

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

        while True:
            name = input("Name: ").strip().lower()
            if name.replace(" ", "").isalpha():
                break
            else:
                print("the name should contain only letters")

        while True:
            price = input("Price: ").strip()
            try:
                price = round(float(price), 2)
                if price < 0:
                    raise ValueError("Price cannot be negative.")
                break
            except ValueError:
                print("Price should consist of numbers")
            
        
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


        special_diet_list = ["vegan", "vegeterian", "keto", "carnivore", ""]
        while True:
            special_diet = input("Choose one:\n1. vegan\n2. vegeterian\n3. keto\n4. carnivore\n5. none of the above\n\nCHOOSE A NUMBER BETWEEN 1 AND 5: ")
            if special_diet in ("1", "2", "3", "4", "5"):
                special_diet = special_diet_list[int(special_diet) - 1]
                if special_diet == "": special_diet = None
                    


                break

        gluten_free = yes_no_input("gluten free? (yes/no)\n")


        lactose_free = yes_no_input("lactose_free? (yes/no)\n")

        availability = "high"

        return name, price, category, special_diet, gluten_free, lactose_free, availability


    values = get_inputs()

    con, cur = get_connection()

    cur.execute("""
    INSERT INTO menu (name, price, category, special_diet, gluten_free, lactose_free, availability)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,values )


    con.commit()
    con.close()
    
    print(f"{values[0]} added to the menu successfully!")
    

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
    while True:

        id, name = get_food_by_name("type the name of the food you want to update: ")
        if id is None:
            print("Food not found.")
        else:
            while True:
                answer = input("""
                choose what you want to change: pick 1-8\n
                1. name\n
                2. price\n
                3. category\n
                4. special diet\n
                5. gluten free\n
                6. lactose free\n
                7. availability\n
                8. exit edit\n
                
                """)

                menu_columns = [
                    "name",
                    "price",
                    "category",
                    "special_diet",
                    "gluten_free",
                    "lactose_free",
                    "availability",
                ]
                try: 
                    answer = int(answer)
                except ValueError:
                    print("number must be whole")
                else:
                    if answer in range(1, 9):
                        if answer == 8:
                            break
                        else:
                            column_to_change = menu_columns[answer - 1]
                            #need to validate the inputs for the columns to update, also the get_inputs() 
                            #inside the add_food needs refactoring
                            #meaning make it global so it can be used from update_food() too
            


def search_by():
    pass

if __name__ == "__main__":
    add_food()