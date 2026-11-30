from database import get_connection


def add_food():

    #helper function for getting all the inputs
    def get_inputs():


        while True:
            name = input("Name: ").strip()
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
                break

        while True: 
            gluten_free = input("gluten free? (yes/no) ").strip().lower()
            if gluten_free in ["yes", "no"]:
                break
            else:
                print("invalid input\n->Write yes or no")


        while True:
            lactose_free = input("lactose free? (yes/no) ").strip().lower()
            if lactose_free in ["yes", "no"]:
                break
            else:
                print("invalid input\n->Write yes or no")

        availability = "high"

        return name, price, category, special_diet, gluten_free, lactose_free, availability
    inputs = get_inputs()
    print(inputs)    
    

def remove_food():
    pass

def update_food():
    pass

def search_by():
    pass

if __name__ == "__main__":
    add_food()