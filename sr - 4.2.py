def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Ділити на нуль не можна")
    return a / b


if __name__ == "__main__":
    print("Мій калькулятор")
    x = float(input("Перше число: "))
    op = input("Операція (+, -, *, /): ")
    y = float(input("Друге число: "))
    if op == "+":
        result = add(x, y)
    elif op == "-":
        result = subtract(x, y)
    elif op == "*":
        result = multiply(x, y)
    elif op == "/":
        result = divide(x, y)
    else:
        print("Невідома операція")
        raise SystemExit
    print("Результат:", result)
