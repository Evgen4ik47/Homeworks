def func(length, symbol, boolean):
    for i in range(length):
        if boolean == True or i == 0 or i == length - 1:
            print(symbol * length)
        else:
            print(symbol + (" " * len(symbol)) * (length - 2) + symbol)


length = int(input("Введите длину: "))
symbol = input("Введите символ: ")

while True:
    answer = input("Заполнить квадрат? (да, нет): ")
    if answer == "Да" or answer == "да":
        boolean = True
        break
    elif answer == "Нет" or answer == "нет":
        boolean = False
        break

func(length, symbol, boolean)