# 3. Списки (Lists):
## Напишіть функцію для обчислення середнього значення списку чисел.
def average_sum(user_list):
    return sum(user_list)/len(user_list)

arr = [1, 2.5, 3, 6]

print(f"1) Среднее значение суммы чисел массива {arr}: {average_sum(arr)}")


## Реалізуйте функцію, яка приймає два списки і повертає список, який містить спільні елементи обох списків.
def get_same_items(list1, list2):
    return [item for item in list1 if item in list2]


arr1 = ['a', 3, 5.8, 'abc', [1, 'c']]
arr2 = [3, 's', [1, 'c'], 5.8, 'hello']
print(f"2) Общие элементы массивов {arr1} и {arr2}: {get_same_items(arr1, arr2)}")

