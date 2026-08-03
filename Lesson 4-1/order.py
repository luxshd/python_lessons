
class Order:

    def __init__(self):
        self.total_price = 0
        self.order_list = []

    def add_product_to_order(self, product_name: str, product_price: float):
        self.order_list.append({'name': product_name, 'price': product_price})

    def get_order_total_price(self):
        for item in self.order_list:
            self.total_price += item['price']
        return self.total_price


order1 = Order()
order1.add_product_to_order("item_1", 20.5)
order1.add_product_to_order("item_2", 30.5)

print(order1.order_list)
print(order1.get_order_total_price())