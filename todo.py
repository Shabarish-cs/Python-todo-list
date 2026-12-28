tasks = []

def add_task(task):
    tasks.append(task)
    print("Task added:", task)

def show_tasks():
    print("My Tasks:")
    for i, task in enumerate(tasks, 1):
        print(i, task)

add_task("Prepare for Vaman Edge interview")
add_task("Practice Python")
show_tasks()
