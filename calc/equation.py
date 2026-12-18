import math
import sys
t = 10000



def solve(a, b, c):
    if a == 0:
            if b == 0:
                return ("линейное", "None", [])
            x = -c / b
            return ("линейное", "None", [x])
    D = b * b - 4 * a * c

    if abs(a) > t or abs(b) > t or abs(c) > t:
                print("ОШИБКА: значение вне допустимого диапазона")
                sys.exit(1)
    
    if a == 0:
        if b != 0:
            print ("Линейное уравнение")
            x = (-c / b)
            print (f"x = {x:.3f}")
        else:
            print("ОШИБКА: это не уравнение, неизвестное отсутствует")
            sys.exit(1)
    
    try:
        a = int(a)
        b = int(b)
        c = int(c)
    except ValueError:
        print("ОШИБКА: коэффициент не является целым числом")
        sys.exit(1)

    if D > 0:
        x1 = (-b + math.sqrt(D)) / (2 * a)
        x2 = (-b - math.sqrt(D)) / (2 * a)
        return ("квадратное", D, [x1, x2])
    elif D == 0:
        x = -b / (2 * a)
        return ("квадратное", D, [x])
    else:
        return ("квадратное", D, [])

def validate(a, b, c):
    if not (-1000 <= a <= 1000 and -1000 <= b <= 1000 and -1000 <= c <= 1000):
        raise ValueError("коэффициенты должны быть в диапазоне [-1000, 1000]")
    if a == 0 and b == 0:
        raise ValueError("уравнение не имеет единственного решения (A = 0 и B = 0)")

def check_coeff(coefficients):
    for name, value in coefficients.items():
        if abs(value) >= t:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")