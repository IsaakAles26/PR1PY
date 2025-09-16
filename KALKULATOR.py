print("Введите первое число")
x = int(input())
print("Введите второе число")
y = int(input())

print("Выберите действие")
print(
    "1 - Сложение",
    "2 - Вычитание",
    "3 - Умножение",
    "4 - Деление с остатком",
    "5 - Возведение в квадрат",
    "6 - Деление на цело",
    "7 - Остаток от деления",
    "8 - Проверка на равенство (x == y)",
    "9 - Проверка на неравенство (x != y)",
    "10 - Логическое И (x > 0 and y > 0)",
    "11 - Логическое ИЛИ (x > 0 or y > 0)",
    "12 - Принадлежность (x in [1, 2, 3, 4, 5])",
    "13 - Тождественность (x is y)",
    sep="\n",
)

deystvie = int(input())

if deystvie == 1:
    print(x, "+", y, "=", x + y)
elif deystvie == 2:
    print(x, "-", y, "=", x - y)
elif deystvie == 3:
    print(x, "*", y, "=", x * y)
elif deystvie == 4 and y != 0:
    print(x, "/", y, "=", x / y)
elif deystvie == 4 and y == 0:
    print("На ноль делить нельзя")
elif deystvie == 5:
    print(f"Квадрат {x} =", x**2)
    print(f"Квадрат {y} =", y**2)
elif deystvie == 6 and y != 0:
    print(x, "//", y, "=", x // y)
elif deystvie == 6 and y == 0:
    print("На ноль делить нельзя")
elif deystvie == 7:
    print(x, "%", y, "=", x % y)
elif deystvie == 8:
    print(f"{x} == {y}:", x == y)
elif deystvie == 9:
    print(f"{x} != {y}:", x != y)
elif deystvie == 10:
    print(f"{x} > 0 and {y} > 0:", x > 0 and y > 0)
elif deystvie == 11:
    print(f"{x} > 0 or {y} > 0:", x > 0 or y > 0)
elif deystvie == 12:
    print(f"{x} in [1, 2, 3, 4, 5]:", x in [1, 2, 3, 4, 5])
elif deystvie == 13:
    print(f"{x} is {y}:", x is y)
else:
    print("Смотри куда жмешь")