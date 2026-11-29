def func(number):
    number = str(number)

    if number == number[::-1]:
        return True
    else:
        return False


number = int(input("Введите число: "))

print(func(number))