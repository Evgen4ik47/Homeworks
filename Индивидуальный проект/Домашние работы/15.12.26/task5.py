import random

health = 80
gold = 0
steps = 0

while health > 0 and gold < 100:
    print(f"Здоровье: {health}")
    print(f"Золото: {gold}")

    print("1. Открыть сундук")
    print("2. Атаковать монстра")
    print("3. Отдохнуть")

    choice = input("Выберите действие: ")

    if choice == "1":
        health -= random.randint(0, 10)
        gold += random.randint(5, 15)

    elif choice == "2":
        health -= random.randint(10, 25)
        gold += random.randint(15, 35)

    elif choice == "3":
        health += random.randint(5, 20)
        gold -= random.randint(1, 5)
        gold = max(0, gold)

    else:
        print("Неверное действие")
        continue

    steps += 1

if health <= 0:
    print("Поражение")
else:
    print("Победа")

print(f"Количество шагов: {steps}")