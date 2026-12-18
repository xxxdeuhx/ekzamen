import math

# MAX_STEPS = 100000
# DIGITS = 4
# M = 5
# shagi = []*M
# for i in range(0, M):
#     r = 2**i
#     shagi.append(r)


# def F_ratio(x):
#     return x / (x + 1)


# def F_root(x):
#     return math.sqrt(x * x)


# FUNCTIONS = {
#     "ratio": (F_ratio, "F(x) = x / (x + 1)",   0,  20, True),
#     "root":  (F_root,  "F(x) = sqrt(x^2)", -5,  5, False),
# }


# def integrate(F, a, b, steps):
#     dx = (b - a) / steps
#     result = 0
#     for i in range(steps):
#         x = a + i * dx
#         result += F(x) * dx
#     return result


# def check_bounds(a, b, low, high, closed):
#     if not (math.isfinite(a) and math.isfinite(b)):
#         raise ValueError("пределы должны быть конечными числами")
#     if a >= b:
#         raise ValueError("начальный предел не меньше конечного")
#     if closed:
#         if a < low or b > high:
#             raise ValueError(f"предел вне промежутка [{low}; {high}]")
#     else:
#         if a <= low or b >= high:
#             raise ValueError(f"предел вне промежутка ({low}; {high})")


# def check_steps(steps):
#     if not (1 <= steps <= MAX_STEPS):
#         raise ValueError(f"количество шагов вне диапазона 1..{MAX_STEPS}")


