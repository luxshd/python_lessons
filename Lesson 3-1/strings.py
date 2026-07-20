# 1. Рядки (Strings):
## Напишіть функцію, яка приймає рядок і повертає його довжину.
def string_length(string):
    return len(string)

user_string = input("Введите строку: ")
result = string_length(user_string)

print(f"1) Длина строки {user_string}: {result} символов")


## Створіть функцію, яка приймає два рядки і повертає об'єднаний рядок.
def concatenate_rows(str_1, str_2):
    return str_1 + str_2

user_string_1, user_string_2 = input("Введите строку 1: "), input("Введите строку 2: ")
result = concatenate_rows(user_string_1, user_string_2)

print(f"Объединение строк {user_string_1} и {user_string_2}: {result}")