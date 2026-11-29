import random

def minimum():
    list1 = [random.randint(1, 20) for i in range(5)]
    result = min(list1)
    
    print(list1)
    print(result)

minimum()