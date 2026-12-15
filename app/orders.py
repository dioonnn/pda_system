from datetime import *
###order_items is a dict with a key of name and value as a tuple in this order
####(price, category, course, comments, quantity)
class Order:
    count = 0
    def __init__(self, order_items: dict, is_first: bool, table: int, altogether= False) -> None:
        """Creates an order object with additional info about the order for printing and logging to happen.

        Args:
            order_items: {(name, comments): (price, category, course, comments, quantity)}
            is_first: True if it is the first order of the table False otherwise.
            table: the number of the table the order belongs to.
            altogether: if the order will follow the serve order or everything will be served together.
        """
        ### IMPORTANT the key of the dictionary is a complex key, 
        # a tuple (name, comments) it serves as an id for foods with different comments it get unpacked
        #only in the print order so that unique name, comment id travels through the whole system 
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



        

    def print_order(self) -> None:
        """Prints the order ticket: header, courses in order (A, M, D), table, number and time"""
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
                for (name, _), details in foods.items(): # unpack the key(name, comment)
                        print(f"{map_course[details[2]]}-> {details[4]} {name.upper()}\n      {details[3]}")
        


        print(f"\n\nNo.: {self.order_number}\nTime: {self.time.strftime("%H:%M")}")
            
