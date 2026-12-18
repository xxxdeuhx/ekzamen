import argparse
import math


def build_parser():
    parser = argparse.ArgumentParser(prog="mathtool", allow_abbrev=False)
    subparsers = parser.add_subparsers(dest="command")

    parser_ex = subparsers.add_parser("ex", help="интеграл", allow_abbrev=False)
    parser_ex.add_argument("--max", type=int, required=True)
    parser_ex.add_argument("--eps", type=float, nargs="+", required=True)

    return parser


def integr(args):
    for eps in args.eps:
        if not math.isfinite(eps) or eps <= 0:
            raise SystemExit(f"Недопустимая точность: {eps}")

    exact = 1 / 3
    data = []

    for M in range(args.max + 1):
        N = 2 ** M
        dx = 1 / N
        integral = sum((i * dx) ** 2 for i in range(N)) * dx
        error = abs(integral - exact)
        data.append((N, integral, error))

    for eps in args.eps:
        suitable = [(N, integral) for N, integral, error in data if error <= eps]

        if not suitable:
            print("NONE")
        elif len(args.eps) == 1:
                print(f"{suitable[0][0]} {suitable[0][1]}")
        else:
                print(f"{suitable[0][0]} {suitable[0][1]} {len(suitable)}")
        


if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "ex":
        integr(args)
    else:
        parser.print_help()