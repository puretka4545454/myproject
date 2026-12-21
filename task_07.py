n = int(input("Количество заказов: "))
marks = [input("Пометка заказа: ") for _ in range(n)]
if marks and marks[0] == "срочно":
    print("Начать со срочного")
else:
    print("Обычная очередь")
