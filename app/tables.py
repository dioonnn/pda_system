# DATA FORMATS
# Incoming batch (create_order arg): {name: (price, category, course, comments, quantity)}
# Running total (self.order):        {name: [quantity, accumulated_price]}


from app.orders import *
from app.database import *

class Table:
    def __init__(self, table_number) -> None:
        """Creates a table.
        Args:
            table_number: the table's number
        
        Attributes:
            active:True if the table is occupied.
            order: running total {name: [quantity, accumulated_price]}.
        """
        self.table_number = table_number
        self.active = False
        self.order = {}
    


    def check_status(self):
        return self.active

    def create_order(self, order:dict, altogether=False) -> Order:
        """
        creates an order and updates the running total (self.orders)

        Args:
            order: {name: (price, category, course, comments, quantity)}.
            altogether: True if the customer want all the foods together.
        
        Returns: an order for this batch
        """
        is_first = not self.active
        if not self.active:
            self.active = True
        for (name, _), details in order.items():
            quantity = details[4]
            price = details[0]
            if name in self.order:
                self.order[name][0] += quantity
                self.order[name][1] += price * quantity
            else:
                self.order[name] = [quantity, price * quantity]
        return Order(order, is_first, self.table_number, altogether)
        


    def edit_table(self, action: int, change: tuple)-> None:
        """edit the number of the table, the status of the table or the quantity of a food

        Args: 
            action: 1-> change the table, 2-> toggle the status, 3-> removes quantity the food
            change: action ==1 -> (tables: list, table number to change)
                    action == 2 ->()
                    action == 3 -> (name, quantity)
        """
        if action == 1:
            tables, table_number = change
            if not tables[table_number].check_status():
                self.table_number = table_number
            else:
                print("the table is already occupied")
        elif action == 2:
            self.active = not self.active
        else:
            (name, _), quantity = change
            price = self.order[name][1] / self.order[name][0]
            self.order[name][0] -= quantity
            self.order[name][1] = price * self.order[name][0]
            if self.order[name][0] <= 0:
                del self.order[name]







                
class MenuItems:
    """In-memory representation of one row of the `menu` table."""

    def __init__(self ,id: int, name:str, price:float, category:str,
                 cuisine:str | None, course:str | None, special_diet: str,
                 gluten_free: int, lactose_free: int, availability: str,
                 ingredients: list[str]) -> None:
        """Create a menu item from a db row plus its ingredients.

        Args:
            id: primary key in the menu table.
            name: name of the food or drink.
            price: price of one unit.
            category: 'food' or 'drinks'.
            cuisine: type of cuisine, may be None.
            course: 'appetizer', 'main' or 'dessert' (None for drinks).
            special_diet: 'vegan', 'vegeterian', 'keto' or 'carnivore', may be None.
            gluten_free: 1 if gluten free, else 0.
            lactose_free: 1 if lactose free, else 0.
            availability: 'high', 'low' or 'unavailable'.
            ingredients: names of the ingredients, from food_ingredients.
        """
        self.id = id
        self.name = name
        self.price = price
        self.category = category
        self.cuisine = cuisine
        self.course = course
        self.special_diet = special_diet
        self.gluten_free = gluten_free
        self.lactose_free = lactose_free
        self.availability = availability
        self.ingredients = ingredients

    def __repr__(self) -> str:
        """returns a string representation of the object instead of the memory location"""
        return f"{self.name} - {self.course}--{self.cuisine}  {self.price} \n--> {self.ingredients}\n\n"


def load_menu_items():
    con, cur = get_connection()
    foods = []
    cur.execute("SELECT m.* FROM menu as m")
    items = cur.fetchall()
    for i in items:
      
        cur.execute(f"""SELECT i.name from ingredients as i
            JOIN food_ingredients as fd ON i.id = fd.ingredient_id
            WHERE fd.food_id = ?
        """, (i[0],))
        ingredients = [row[0] for row in cur.fetchall()]
        foods.append(MenuItems(i[0], i[1], i[2], i[3], i[4], i[5], i[6], i[7], i[8], i[9], ingredients))
    con.commit()
    con.close()
    return foods