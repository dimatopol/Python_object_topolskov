# Вывести числа от A до B включительно.
# Каждое следующее число повторяется на один раз больше.

a = input("Введите первое число: ")
while type(a) != int:
    try:
        a = int(a)
    except ValueError:
        print("Неправильно ввели!")
        a = input("Введите первое число: ")

b = input("Введите второе число: ")
while type(b) != int or a >= b:
    try:
        b = int(b)
        if a >= b:
            print("A должно быть меньше B!")
            b = input("Введите второе число: ")
    except ValueError:
        print("Неправильно ввели!")
        b = input("Введите второе число: ")

i = a
while i <= b:
    k = 1
    while k <= i - a + 1:
        print(i, end=" ")
        k += 1
    print()
    i += 1
