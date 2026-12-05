def XY_line():
    length = int(input("Введите длину линии: "))
    axis = input("Ось X или Y? (x, y): ")
    symbol = input("Введите символ: ")
    
    if axis == "x":
        for i in range(length):
            print(symbol, end="")
    elif axis == "y":
        for i in range(length):
            print(symbol)
            
XY_line()