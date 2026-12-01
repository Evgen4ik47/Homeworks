import random

list1 = [random.randint(1, 20) for i in range(5)]

def min_index(list):
    if not list:
        return None
    
    min_num = min(list)
    return list.index(min_num)

print(f"Список: {list1}\nИндекс минимального числа: {min_index(list1)}")