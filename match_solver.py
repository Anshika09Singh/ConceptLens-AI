import sympy as sp

def solve_equation(equation):

    x = sp.symbols('x')

    expr = sp.sympify(equation)

    solution = sp.solve(expr, x)

    return solution