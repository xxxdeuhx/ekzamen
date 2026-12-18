# Для нескольких точностей: parser.add_argument("--eps", type=float, nargs="+", required=True)

# math.isfinite(x) проверяет, что x конечно. Сначала выполните import math.
import argparse
import math


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command")

    parser_ex = subparsers.add_parser("ex", help="интеграл", allow_abbrev=False)
    parser_ex.add_argument("--max", type=int, required=True, dest="max_pow")
    parser_ex.add_argument("--eps", type=float, nargs="+", required=True)

    return parser


def integr(args):

    for eps in args.eps:
        if not math.isfinite(eps) or eps <= 0:
            raise SystemExit(f"Недопустимая точность: {eps}")

    if args.max_pow < 0:
        raise SystemExit("--max не может быть отрицательным")

    exact = 1 / 3
    results = [None] * len(args.eps)

    for M in range(args.max_pow + 1):
        N = 2 ** M
        dx = 1 / N
        integral = sum((i * dx) ** 2 for i in range(N)) * dx
        error = abs(integral - exact)

        for i, eps in enumerate(args.eps):
            if results[i] is None and error <= eps:
                results[i] = (N, integral)

        if all(r is not None for r in results):
            break

    for r in results:
        if r is None:
            print("NONE")
        else:
            print(f"{r[0]} {r[1]}")


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "ex":
        integr(args)
    else:
        parser.print_help()