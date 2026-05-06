grade = int(input("Введіть оцінку (1-12)"))

if 1 <= grade <= 3:
    print("Рівень: Початковий")
elif 4 <= grade  <= 6:
    print("Рівень: Середній")
elif 7 <= grade <= 9:
    print("Рівень: Достатній")
elif 10 <= grade <= 12:
    print("Рівень: Високий")
else:
    print("Некоректна оцінка")