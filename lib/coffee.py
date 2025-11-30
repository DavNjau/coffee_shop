class Coffee:
    all_coffee = []

    def __init__(self, name):
        self._name = name
        Coffee.all_coffee.append(self)

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if isinstance(value, str) and len(value) >= 3:
            self._name = value
        else:
            raise ValueError("Name must be a string, atleast 3 characters long.")
        
    def orders(self):
        from order import Order
        for order in Order.all_orders:
            if order.coffee == self:
                return order
            
    def customer(self):
        return list({order.customer for order in self.orders()})

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        if not orders:
            return 0
        return sum(order.price for order in orders) / len(orders)
    