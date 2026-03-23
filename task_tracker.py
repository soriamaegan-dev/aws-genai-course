class Task:
    def __init__(self, name, priority):
        self.name = name
        self.priority = int(priority)

    def __str__(self):
        return f"[Priority {self.priority}] {self.name}"

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, priority):
        task = Task(name, priority)
        self.tasks.append(task)
        print(f"Task '{name}' added.")

    def remove_task(self, index):
        if index < 0 or index >= len(self.tasks):
            print(f"Invalid index. Please enter a number between 0 and {len(self.tasks) - 1}.")
            return
        removed = self.tasks[index]
        self.tasks.pop(index)
        print(f"Task '{removed.name}' removed.")

    def list_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            sorted_tasks = sorted(self.tasks, key=lambda t: t.priority)
            for i, task in enumerate(sorted_tasks):
                print(f"{i}: {task}")

def main():
    manager = TaskManager()
    while True:
        print("\n1. Add Task\n2. Remove Task\n3. List Tasks\n4. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Task name: ")
            while True:
                priority = input("Priority (1-5): ")
                if priority.isdigit() and 1 <= int(priority) <= 5:
                    break
                print("Invalid priority. Please enter a number between 1 and 5.")
            manager.add_task(name, priority)
        elif choice == "2":
            raw = input("Task index to remove: ")
            if not raw.isdigit():
                print("Invalid input. Please enter a valid number.")
            else:
                manager.remove_task(int(raw))
        elif choice == "3":
            manager.list_tasks()
        elif choice == "4":
            break

if __name__ == "__main__":
    main()