expenses = {}

while True:
    text = input("Введите категорию и сумму или стоп: ")

    if text == "стоп":
        break

    category, amount = text.split()
    amount = float(amount)

    if category in expenses:
        expenses[category].append(amount)
    else:
        expenses[category] = [amount]

total = 0
max_sum = 0
max_category = ""

for i in expenses:
    category_sum = sum(expenses[i])
    total += category_sum

    print(f"{i}: {category_sum}")

    if category_sum > max_sum or max_category == "":
        max_sum = category_sum
        max_category = i

if len(expenses) > 0:
    average = total / len(expenses)

    print(f"Общая сумма расходов: {total}")
    print(f"Категория с максимальными расходами: {max_category}")
    print(f"Средний расход по категориям: {average}")
else:
    print("Расходов нет")