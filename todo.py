# GitHub Projects — это встроенный планировщик задач в GitHub, привязанный к коду и пул-реквестам.
# Kanban-доска показывает все задачи в виде карточек по колонкам, чтобы команда видела общий прогресс. В шаблоне Board их четыре:
# • To Do — нужно сделать.
# • In Progress — сейчас в работе.
# • Review — код написан и ждёт проверки.
# • Done — проверено и готово.
# Правило 1–2 задач в In Progress запрещает брать больше двух задач одновременно. Это нужно, чтобы люди не распылялись: меньше переключений между задачами — меньше ошибок и быстрее доводится до конца начатая работа.

def add_task(tasks: list[str], text: str) -> None:
    tasks.append(text)

def list_tasks(tasks: list[str]) -> None:
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

if __name__ == "__main__":
    l = []
    add_task(l, "123")
    add_task(l, "abc")
    list_tasks(l)