import random

list1 = [random.randint(1, 10) for i in range(5)]

def index(list):
    return list.index(min(list))

print(index(list1))