class Product:

    def __init__(self, name: str, category: str, price: float, stock: int):
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    # price setter
    def set_price(self, upd_price: float):
        self.price = upd_price

    # stock setter
    def set_stock(self, upd_stock: int):
        self.stock = upd_stock