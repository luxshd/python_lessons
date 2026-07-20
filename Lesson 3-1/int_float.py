# 2. Числа (Int/float):
## Реалізуйте функцію, яка приймає число і повертає його квадрат.
def get_square(n):
    return num**2

num = 4

print(f"1) Квадрат числа {num}: {get_square(num)}")


## Створіть функцію, яка приймає два числа і повертає їхню суму.
def get_sum(n_1, n_2):
    # return num_1 + num_2
    # ИЛИ
    return sum([n_1, n_2])

num_1, num_2 = 5, 3.6

print(f"2) Сумма чисел {num_1} и {num_2}: {get_sum(num_1, num_2)}")


## Створіть функцію яка приймає 2 числа типу int, виконує операцію ділення та повертає чілу частину і залишок.
def num_separation(n_1, n_2):
    int_division = n_1 // n_2
    reminder = n_1 % n_2
    return int_division, reminder

num_1, num_2 = 7, 4
res = num_separation(num_1, num_2)
print(f"3) Результат деления {num_1} на {num_2}:")
print(f"   Целая часть: {res[0]}, остаток: {res[1]}")