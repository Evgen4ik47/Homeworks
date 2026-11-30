import random

def sorting(text):
    string_list = text.split()
    
    numbers_list = []
    for item in string_list:
        numbers_list.append(int(item))
        
    numbers_list.sort()
    
    result_list = []
    for number in numbers_list:
        result_list.append(str(number))
    
    result = " ".join(result_list)
    return result

numbers = "11 9 14 7 230 123 883"
print(sorting(numbers))