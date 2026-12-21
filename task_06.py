n = int(input("Количество чисел: "))
first_negative = None
for _ in range(n):
    number = int(input("Число: "))
    if number < 0 and first_negative is None:
        first_negative = number
if first_negative is None:
    print("Отрицательных нет")
else:
    print(f"Первое отрицательное: {first_negative}")
