class Customer:

    def __init__(self, name: str, email: str, order_list: list):
        self.name = name
        self.email = email
        self.order_list = order_list

    def add_new_order(self, new_order: str):
        self.order_list.append(new_order)