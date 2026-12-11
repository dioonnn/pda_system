from datetime import *
###order_items is a dict with a key of name and value as a tuple in this order
####(price, category, course, comments, quantity)
class Order:
    count = 0
    def __init__(self, order_items: dict, is_first: bool, table, altogether= False):
        Order.count +=1

        self.order_items = order_items
        self.time = datetime.now()
        self.altogether = altogether
        self.order_number = Order.count
        self.is_first = is_first
        self.table = table


        self.foods = {}
        self.drinks = {}
        for key, value in self.order_items.items():
            if self.order_items[key][1] == "food":
                self.foods[key] = value
            else:
                self.drinks[key] = value

        self.courses = [[],[],[]]

        for name, details in self.foods.items():
            if details[2] == "appetizer":
                self.courses[0].append({name: details})
            elif details[2] == "main":
                self.courses[1].append({name: details})
            else:
                self.courses[2].append({name: details})



        

    def print_order(self):
        map_course = {
            "appetizer" : "A",
            "main" : "M",
            "dessert": "D"
        }

        if self.is_first:
            print("---NEW ORDER---\n\n")
        else:
            print("---EXTRA---\n\n")
        print(f"Table: {self.table}")
        if self.altogether:
            print("---Altogether---\n")

        for course_list in self.courses:
            for foods in course_list:
                for name, details in foods.items():
                        print(f"{map_course[details[2]]}-> {details[4]} {name.upper()}\n      {details[3]}")
        


        print(f"\n\nNo.: {self.order_number}\nTime: {self.time.strftime("%H:%M")}")
            
