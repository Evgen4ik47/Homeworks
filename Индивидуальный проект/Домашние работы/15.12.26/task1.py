list1 = []

for i in range(6):
    text = input("Введите строку: ")
    list1.append(text)

total = 0
for i in list1:
    no_spaces = i.replace(" ", "")
    total += len(no_spaces)

shortest = min(list1, key=len)

list1_backwards = list1[::-1]

print(f"Всего символов: {total}")
print(f"Самая короткая строка: {shortest}")
print("Строки в обратном порядке:")
for i in list1_backwards:
    print(f"    {i} - длина: {len(i)}")