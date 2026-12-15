from app.database import initialize_db
from app.menu import *
from app.tables import *
from app.orders import *
from app.billing import *

initialize_db()
import_from_csv()

#add_food()
#update_food()
#filtered_search()
#remove_food()
tables = {i: Table(i) for i in range(1, 31)}






#testing_food_print = {
 #   "nionios": (12.5, "food", "main","as hot as possible", 4),
  #  "relos": (30, "food", "appetizer", "as cold as possible", 3),
   # "zisis": (45, "food", "main", "with no salt", 5),
    #"kapas": (70, "food", "appetizer", "make it spicy", 1)
#}
#order = tables[12].create_order(testing_food_print)
#order1 = tables[12].create_order(testing_food_print)
#order2 = tables[13].create_order(testing_food_print)
#Bill(tables[12].order).print_bill()
#Bill(tables[13].order).print_bill()
#print(Bill.total)





