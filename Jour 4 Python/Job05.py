def calcule(num1, operator, num2):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        return num1 / num2 if num2 != 0 else "Erreur : division par zero"
    elif operator == '%':
        return num1 % num2
    else:
        return "Operateur inconnu"

print(calcule(5, '+', 3))
print(calcule(10, '/', 0))
print(calcule(7, '*', 3))
