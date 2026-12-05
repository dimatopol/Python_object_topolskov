# Функция вычисления периметра и площади прямоугольника

def RectPS(x1, y1, x2, y2):
    a = abs(x2 - x1)
    b = abs(y2 - y1)

    P = 2 * (a + b)
    S = a * b

    return P, S


# Ввод координат трех прямоугольников
i = 1

while i <= 3:
    print("Прямоугольник", i)

    try:
        x1 = float(input("Введите x1: "))
        y1 = float(input("Введите y1: "))
        x2 = float(input("Введите x2: "))
        y2 = float(input("Введите y2: "))

        # Вызов функции
        P, S = RectPS(x1, y1, x2, y2)

        print("Периметр:", P)
        print("Площадь:", S)

        i += 1

    except ValueError:
        print("Неправильно ввели координаты! Повторите ввод.")
