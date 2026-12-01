def sort_numbers():
    text = input("Введите числа через пробел: ")
    parts = text.split()
    
    numbers = []
    for item in parts:
        numbers.append(int(item))
        
    numbers.sort()
    
    result = ""
    for num in numbers:
        result += str(num) + " "
        
    print(result)
    
sort_numbers()