def compare_lists(list1, list2):
    common = []
    only_first = []
    only_second = []

    for i in list1:
        if i in list2 and i not in common:
            common.append(i)
        elif i not in list2 and i not in only_first:
            only_first.append(i)

    for i in list2:
        if i not in list1 and i not in only_second:
            only_second.append(i)

    return common, only_first, only_second


list1 = ["apple", "banana", "cherry", "apple"]
list2 = ["banana", "date", "cherry", "elderberry"]

common, only_first, only_second = compare_lists(list1, list2)

print(f"Общие: {common}")
print(f"Только в первом: {only_first}")
print(f"Только во втором: {only_second}")