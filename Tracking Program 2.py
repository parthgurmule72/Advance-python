class Order:
    def __init__(self, oid, name, total):
        self.oid = oid
        self.name = name
        self.total = total

    def display(self):
        category = "Priority Shipping" if self.total >= 1500 else "Standard Shipping"
        print(self.oid, self.name, self.total, category)

class OnlineStore:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def display_orders(self):
        for order in self.orders:
            order.display()

store = OnlineStore()

store.add_order(Order(101, "Rahul", 2000))
store.add_order(Order(102, "Priya", 1200))
store.add_order(Order(103, "Amit", 1800))

store.display_orders()