from app.orders import *


class Table:
    def __init__(self, table_number):
        self.table_number = table_number
        self.active = False
        self.order = {}
    


    def check_status(self):
        return self.active

    def create_order(self, order:dict, altogether=False):
        is_first = not self.active
        if not self.active:
            self.active = True
        for item, details in order.items():
            quantity = details[4]
            price = details[0]
            if item in self.order:
                self.order[item][0] += quantity
                self.order[item][1] += price * quantity
            else:
                self.order[item] = [quantity, price * quantity]
        return Order(order, is_first, self.table_number, altogether)
        



    ### first we implement the create order method
    def edit_table(self, action, change):
        if action == 1:
            tables, table_number = change
            if not tables[table_number].check_status():
                self.table_number = table_number
            else:
                print("the table is already occupied")
        elif action == 2:
            self.active = not self.active
        else:
            id, quantity = change
            self.order[id] -= quantity







                
class MenuItems:
    def __init__(self ,id, name, price, category, cuisine, course, special_diet, gluten_free, lactose_free, availability, ingredients):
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

    def __repr__(self):
        return f"{self.name} - {self.course}--{self.cuisine}  {self.price} \n--> {self.ingredients}\n\n"
