def anagram_checker():
    str1 = input("Введите первое слово: ")
    str2 = input("Введите второе слово: ")
    
    clear_str1 = str1.replace(" ", "").lower()
    clear_str2 = str2.replace(" ", "").lower()
    
    print(sorted(clear_str1) == sorted(clear_str2))
    
anagram_checker()