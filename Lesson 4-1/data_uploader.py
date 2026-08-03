import openpyxl
from customer import Customer
from product import Product

# Загрузка и создание пользователей и товаров из xlsx
# Сохраняю только в функции, так как в ДЗ не уточняется, куда и как именно применить далее данные

# Загрузка клиентов
def read_customers_xlsx():
    customers_list = []

    book = openpyxl.open("data.xlsx", read_only=True)
    sheet = book.active
    for row in range(2, sheet.max_row):
        name = sheet[row][0].value
        email = sheet[row][1].value
        order = sheet[row][2].value

        customers_list.append(Customer(name, email, order))

    return customers_list

# Пример работы скрипта
customers = read_customers_xlsx()
print("Список загруженных пользователей:")
for customer in customers:
    print(customer.name, customer.email)


# Загрузка товаров
def read_products_xlsx():
    products_list = []

    book = openpyxl.open("products.xlsx", read_only=True)
    sheet = book.active
    for row in range(2, sheet.max_row):
        name = sheet[row][0].value
        category = sheet[row][1].value
        price = sheet[row][2].value
        stock = sheet[row][3].value

        products_list.append(Product(name, category, price, stock))

    return products_list

# Пример работы скрипта
products = read_products_xlsx()
print("\n Список загруженных товаров:")
for product in products:
    print(product.name, product.category, product.price, product.stock)
