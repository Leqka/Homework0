a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))

print("Сума:", a + b)
print("Різниця:", a - b)
print("Добуток:", a * b)

if b != 0:
    print("Частка:", a / b)
else:
    print("Ділення на нуль неможливе")