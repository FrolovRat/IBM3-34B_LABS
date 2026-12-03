import sys
import math


def get_coefficient(index, prompt):
    """
    Получение коэффициента из командной строки или ввода с клавиатуры"""
    if index < len(sys.argv):
        try:
            coef = float(sys.argv[index])
            print(f"{prompt}: {coef} (из командной строки)")
            return coef
        except ValueError:
            print(f"Некорректное значение '{sys.argv[index]}' в командной строке")
    

    while True:
        try:
            coef = float(input(f"{prompt}: "))
            return coef
        except ValueError:
            print("Ошибка! Введите корректное число.")


def solve_biquadratic(a, b, c):
    """
    Решение биквадратного уравнения ax^4 + bx^2 + c = 0
    Возвращает список действительных корней
    """
    if a == 0:
        if b == 0:
            if c == 0:
                return "Уравнение имеет бесконечно много решений"
            else:
                return []
        else:
            discriminant = -c / b
            if discriminant < 0:
                return []
            elif discriminant == 0:
                return [0.0]
            else:
                root = math.sqrt(discriminant)
                return sorted([-root, root])
    
    discriminant = b * b - 4 * a * c
    
    print(f"\nДискриминант: D = {discriminant}")
    
    if discriminant < 0:
        return []
    
    if discriminant == 0:
        t = -b / (2 * a)
        t_roots = [t]
    else:
        sqrt_d = math.sqrt(discriminant)
        t1 = (-b + sqrt_d) / (2 * a)
        t2 = (-b - sqrt_d) / (2 * a)
        t_roots = [t1, t2]
    
    print(f"Корни квадратного уравнения (t = x²): {t_roots}")
    
    x_roots = []
    for t in t_roots:
        if t > 0:
            root = math.sqrt(t)
            x_roots.extend([-root, root])
        elif t == 0:
            x_roots.append(0.0)
    
    return sorted(x_roots)


def main():
    """
    Главная функция программы
    """
    print("=" * 50)
    print("Решение биквадратного уравнения ax^4 + bx^2 + c = 0")
    print("=" * 50)
    
    a = get_coefficient(1, "Введите коэффициент A")
    b = get_coefficient(2, "Введите коэффициент B")
    c = get_coefficient(3, "Введите коэффициент C")
    
    print(f"\nУравнение: ({a})x^4 + ({b})x^2 + ({c}) = 0")
    
    roots = solve_biquadratic(a, b, c)
    
    print("\n" + "=" * 50)
    if isinstance(roots, str):
        print(roots)
    elif len(roots) == 0:
        print("Действительных корней нет")
    else:
        print(f"Количество действительных корней: {len(roots)}")
        for i, root in enumerate(roots, 1):
            print(f"x{i} = {root:.6f}")
    print("=" * 50)


if __name__ == "__main__":
    main()