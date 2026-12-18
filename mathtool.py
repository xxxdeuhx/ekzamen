import sys
import cli
import calc.equation


def main(argv):
    parser = cli.build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0
    if args.command == "solve":
        kind, d, roots = calc.equation.solve(args.a, args.b, args.c)
        print(kind, d, roots)
    elif args.command == "integrate":
        print(f"интеграл от {args.start} до {args.to} за {args.steps} шагов")

    return 0


def handle_integrate(args):
    F, formula, low, high, closed = calc.integration.FUNCTIONS[args.func]

    calc.integration.check_bounds(args.start, args.to, low, high, closed)
    calc.integration.check_steps(args.steps)

    print(formula)

    result = calc.integration.integrate(F, args.start, args.to, args.steps)
    print(f"Значение интеграла: {result:.{calc.integration.DIGITS}f}")
    return 0

def handle_solve(args):
    calc.equation.check_coeff({"A": args.a, "B": args.b, "C": args.c})
    calc.equation.validate(args.a, args.b, args.c)
    kind, d, roots = calc.equation.solve(args.a, args.b, args.c)
    print(kind, d, roots)
    return 0

def main(argv):
    parser = cli.build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return handle_solve(args)
        elif args.command == "integrate":
            return handle_integrate(args)
    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1




    
if __name__ == "__main__":
     sys.exit(main(sys.argv[1:]))









# if __name__ == "__main__":
#     sys.exit(main(sys.argv[1:]))
