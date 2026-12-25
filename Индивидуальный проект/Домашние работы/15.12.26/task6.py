import random

words = ["машина", "яблоко", "собака", "дорога", "телефон"]

word = random.choice(words)
attempts = 6
used_letters = []
hidden_word = "_" * len(word)

print(f"Слово: {hidden_word}")

while attempts > 0 and hidden_word != word:
    letter = input("Введите букву: ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Введите одну букву")
        continue

    if letter in used_letters:
        print("Вы уже вводили эту букву")
        continue

    used_letters.append(letter)

    if letter not in word:
        attempts -= 1

    hidden_word = ""

    for i in word:
        if i in used_letters:
            hidden_word += i
        else:
            hidden_word += "_"

    print(f"Слово: {hidden_word}")
    print(f"Осталось попыток: {attempts}")
    print(f"Использованные буквы: {used_letters}")

if hidden_word == word:
    print("Победа!")
else:
    print(f"Поражение! Загаданное слово: {word}")