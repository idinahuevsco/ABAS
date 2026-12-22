import math
n = int(input("Введіть ціле число від 1 до 10: "))

if n < 1 or n > 10:
    print("Помилка! Число повинно бути від 1 до 10.")
else:
    print("Додатні дільники числа:")
    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)
            count += 1
    print("Кількість дільників:", count)
    digit_sum = 0
    for digit in str(n):
        digit_sum += int(digit)
    result = math.gcd(n, digit_sum)
    print("Сума цифр:", digit_sum)
    print("НСД числа та суми цифр:", result)
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print("Факторіал:", factorial)
