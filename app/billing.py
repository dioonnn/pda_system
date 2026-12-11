from datetime import *

class Bill:

    count = 0
    total = 0
    def __init__(self, order: dict, table_number: int) -> None:
        """Create a bill from a table's running order.

        Args:
            order: {name: [quantity, accumulated_price]}
            table_number: the table this bill belongs to.

        """
        self.table_number = table_number
        self.time = datetime.now()
        self.order = order
        Bill.count +=1
        self.bill_number = Bill.count
        Bill.total += sum(details[1] for details in self.order.values())



    def print_bill(self) -> None:
        """Print the bill with items line totals and the grand total."""
        accumulated_sum = 0
        print("some general info about the owner yada yada...\n\n")
        for item, details in self.order.items():
            print(f"{details[0]} {item}    {details[1]}\n")
            accumulated_sum += details[1]

        print(f"\n\nTotal: {accumulated_sum}\nTable: {self.table_number}\n{self.time.strftime('%Y-%m-%d %H:%M:%S')}")


