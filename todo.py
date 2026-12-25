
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