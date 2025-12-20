# Роман Ковальчук Ввариант 5
n = input("Введите 8-значное число: ")

if len(n) == 8 and n.isdigit():
    s = sum(int(digit) for digit in n)
    print("Сумма цифр =", s)
else:

    print("Ошибка: введите корректное 8-значное число")
