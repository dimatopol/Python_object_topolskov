# Найти частное и остаток от деления N на K.
# Использовать только операции сложения и вычитания.

n = input("Введите N: ")
while type(n) != int or n <= 0:
    try:
        n = int(n)
        if n <= 0:
            print("Число должно быть положительным!")
            n = input("Введите N: ")
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите N: ")

k = input("Введите K: ")
while type(k) != int or k <= 0:
    try:
        k = int(k)
        if k <= 0:
            print("Число должно быть положительным!")
            k = input("Введите K: ")
    except ValueError:
        print("Неправильно ввели!")
        k = input("Введите K: ")

s = 0
r = n

while r >= k:
    r -= k
    s += 1

print("Частное:", s)
print("Остаток:", r)
