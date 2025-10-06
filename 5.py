
def evaluate_polynomial(coef, x):

    result = 0
    power = len(coef) - 1
    for coef in coef:
        result += coef * (x ** power)
        power -= 1
    return result

coefficients = [3, 2, 0, 0]
x = 5

print("f(", x, ") =", evaluate_polynomial(coefficients, x))