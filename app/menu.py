from app.database import get_connection


def add_food():
    """
    Adds a new food item in the menu
    Prompts user for input and inserts into database
    """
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
        food = input("Type the food you want to remove from the menu: \n").strip().lower()
        
        
        
        cur.execute("SELECT id FROM menu where name = ?", (food,))
        result = cur.fetchone()
        if result is None:
            print("Food not found\n\n")
        else:
            cur.execute("DELETE FROM menu WHERE id = ?", result)
            con.commit()
            con.close()

            print(f"{food.capitalize()} was deleted successfully!")
            break

        


def update_food():
    pass

def search_by():
    pass

if __name__ == "__main__":
    add_food()