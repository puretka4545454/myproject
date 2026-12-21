nickname = input("Ник: ") or "аноним"
city = input("Город: ") or "не указан"
phone = input("Телефон: ")
email = input("Почта: ")
contact = phone or email or "нет контактов"
print(f"Ник: {nickname}")
print(f"Город: {city}")
print(f"Контакт: {contact}")
