mobile = input("Мобильный телефон: ")
home = input("Домашний телефон: ")
work = input("Рабочий телефон: ")
phone = mobile or home or work or "не указан"
print(f"Телефон для связи: {phone}")
