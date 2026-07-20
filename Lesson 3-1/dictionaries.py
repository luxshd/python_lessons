# 4. Словники (Dictionaries):
## Створіть функцію, яка приймає словник і виводить всі ключі цього словника.
def get_keys(dict):
    return  [key for key in dict.keys()]

dict1 = {"a": "abc", 1: "a", 3.5: "text"}
print(f"1) Ключи словаря {dict1}: ")
print(*get_keys(dict1), sep=',')


## Реалізуйте функцію, яка приймає два словники і повертає новий словник, який є об'єднанням обох словників.
def merge_dictionaries(dict1, dict2):
    return dict1 | dict2

dict1 = {"a": "abc", "b": "text"}
dict2 = {1: "text", 2: "text'}", "a": "abcd"}

print(f"2) Объединение словарей {dict1} и {dict2}: {merge_dictionaries(dict1, dict2)}")