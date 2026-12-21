import random

def random_integer(start, end):
    return random.randint(start, end)

def random_list(count, start=1, end=100):
    result = []
    for _ in range(count):
        result.append(random.randint(start, end))
    return result

def shuffle(items):
    random.shuffle(items)
    return items