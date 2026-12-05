import random

def max_number(numbers: list[int]) -> int: # тут понты
    result = max(numbers)
    return result

print(max_number([random.randint(1, 30) for i in range(4)]))