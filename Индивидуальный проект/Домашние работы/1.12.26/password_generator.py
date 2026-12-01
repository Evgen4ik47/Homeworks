import random

def password_generator():
    print("--- Генератор надежных паролей ---")
    
    while True:
        length_input = input("Введите длину пароля (от 6 до 32 символов): ")
        try:
            length = int(length_input)
            if length < 6 or length > 32:
                print("Ошибка: длина должна быть от 6 до 32 символов.")
            else:
                break
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            
    use_digits = input("Использовать цифры? (да/нет): ").lower()
    use_symbols = input("Использовать специальные символы (!@#$%^&*)? (да/нет): ").lower()
    
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if use_digits == "да":
        characters += "0123456789"
    if use_symbols == "да":
        characters += "!@#$%^&*"
        
    password = ""
    for _ in range(length):
        password += random.choice(characters)
        
    if length >= 12 and use_digits == "да" and use_symbols == "да":
        safety = "Высокая"
    elif length >= 8:
        safety = "Средняя"
    else:
        safety = "Слабая"
        
    print("\n--- Результат ---")
    print(f"Ваш новый пароль: {password}")
    print(f"Надежность пароля: {safety}")
    
password_generator()