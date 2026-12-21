# ДЗ 12, задача 7 «Равны и одинаковы» (средняя)
# Задачник, задача 3.12.7: https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p7
#
# Вводятся количество чисел, сами числа и ещё одно, новое число. Создайте список a из первых чисел, список b = a.copy() и c = a. Выведите три строки: a == b: …, a is b: …, a is c: …. Затем добавьте новое число в список через имя c и выведите списки a и b и снова a == b: ….
#
# Подсказка: is проверяет, что это один и тот же объект. Равное содержимое проверяет ==. Имена a и c ведут к одному списку.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   3
#   1
#   2
#   3
#   4
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [1, 2, 3, 4]
#   b: [1, 2, 3]
#   a == b: False
#
# Пример 2
# Ввод:
#   0
#   7
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [7]
#   b: []
#   a == b: False

# Решение
a = [int(input("Число: ")) for _ in range(int(input("Количество чисел: ")))]
b = a.copy()
c = a
new_number = int(input("Новое число: "))
print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)
c.append(new_number)
print("a:", a)
print("b:", b)
print("a == b:", a == b)
