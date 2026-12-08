from datetime import *
###foods is a dict with a key of name and value as a tuple in this order
####(price, category, course, comments)
class Order:
    count = 0
    def __init__(self, order_items: dict, serve_order= "default"):
        Order.count +=1

        self.order_items = order_items
        self.time = datetime.now()
        self.serve_order = serve_order
        self.order_number = Order.count

        self.foods = []
        self.drinks = []

        for key, value in self.order_items.items():
            if self.order_items[key][1] == "food":
                self.foods.append({key: value})
            else:
                self.drinks.append({key: value})

        
        #TO DO implement the first print message for foods and for drinks