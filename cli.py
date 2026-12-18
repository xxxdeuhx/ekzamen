import argparse
import calc.integration


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command")

    parser_ex = subparsers.add_parser("ex", help="интеграл", allow_abbrev=False)
    parser_ex.add_argument("--max", type=int, required=True)
    parser_ex.add_argument("--eps", type=float, required=True)

    p_solve = subparsers.add_parser("solve", help="найти корни уравнения", allow_abbrev=False)
    p_solve.add_argument("--a", type=float, required=True, help="коэффициент a")
    p_solve.add_argument("--b", type=float, required=True, help="коэффициент b")
    p_solve.add_argument("--c", type=float, required=True, help="коэффициент c")



    p_int = subparsers.add_parser("integrate", help="численное интегрирование", allow_abbrev=False)
    p_int.add_argument("--func", type=str, required=True,
                       choices=sorted(calc.integration.FUNCTIONS),
                       help="имя функции")
    p_int.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    p_int.add_argument("--to", type=float, required=True, help="верхний предел")
    p_int.add_argument("--steps", type=int, required=True, help="число шагов")
    args = parser.parse_args()
    return parser