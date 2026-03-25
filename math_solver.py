import sympy as sp

def solve_math(question):

    try:
        x = sp.symbols('x')

        expression = question.replace("^", "**")

        expr = sp.sympify(expression)

        solution = sp.solve(expr, x)

        return solution

    except:
        return None