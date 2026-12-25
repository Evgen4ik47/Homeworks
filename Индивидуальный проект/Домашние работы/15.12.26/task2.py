for i in range(5):
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    operation = input("Выберите операцию (+, -, *, /): ")
    
    if operation == "+":
        print(f"{a} + {b} = {a + b}")
    elif operation == "-":
        print(f"{a} - {b} = {a - b}")
    elif operation == "*":
        print(f"{a} * {b} = {a * b}")
    elif operation == "/":
        if b == 0:
            print("Ошибка: деление на ноль")
        else:
            print(f"{a} / {b} = {a / b}")
    
    decision = input("Продолжить? (да, нет): ")
    
    if decision == "нет":
        break