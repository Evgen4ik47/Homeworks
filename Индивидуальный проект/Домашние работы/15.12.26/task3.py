warehouse = {}

while True:
    print("1. Добавить товар")
    print("2. Удалить товар")
    print("3. Изменить цену")
    print("4. Общая стоимость товаров")
    print("5. Товары с малым количеством")
    print("6. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        name = input("Введите название товара: ")
        amount = int(input("Введите количество: "))

        if name in warehouse:
            old_amount, price = warehouse[name]
            warehouse[name] = (old_amount + amount, price)
        else:
            price = float(input("Введите цену: "))
            warehouse[name] = (amount, price)

    elif choice == "2":
        name = input("Введите название товара: ")

        if name in warehouse:
            del warehouse[name]
        else:
            print("Товар не найден")

    elif choice == "3":
        name = input("Введите название товара: ")

        if name in warehouse:
            price = float(input("Введите новую цену: "))
            amount = warehouse[name][0]
            warehouse[name] = (amount, price)
        else:
            print("Товар не найден")

    elif choice == "4":
        total = 0

        for i in warehouse:
            amount, price = warehouse[i]
            total += amount * price

        print(f"Общая стоимость товаров: {total}")

    elif choice == "5":
        number = int(input("Введите количество: "))

        for i in warehouse:
            amount = warehouse[i][0]

            if amount < number:
                print(f"{i} - {amount} шт.")

    elif choice == "6":
        break