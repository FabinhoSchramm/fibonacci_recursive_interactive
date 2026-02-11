def calcular_fibonacci_anterior(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        element1 = 0
        element2 = 1
        for i in range(1, n):
            e = element1
            element1 = element1 + element2
            element2 = e
        print(element1, element2)
        return element1 + element2

def fibonacci_interactive(n):
    if n == 0:
        return n
    elif n == 1:
        return n
    else:
        return calcular_fibonacci_anterior(n)

def fibonacci_recursive(n):
    if n == 0:
        return n
    elif n == 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

print(calcular_fibonacci_anterior(10))
print(fibonacci_interactive(10))
print(fibonacci_recursive(10))