def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    finally:
        print("Attempted division")

print(safe_divide(10, 2))
print(safe_divide(5, 0))
