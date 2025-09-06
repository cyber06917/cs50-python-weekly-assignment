def evaluate_expression(expression):
    try:
        result = eval(expression)
        return float(result)
    except (SyntaxError, ZeroDivisionError, ValueError, NameError):
        return "Invalid expression"


expression = input("Expression: ")
print(evaluate_expression(expression))
