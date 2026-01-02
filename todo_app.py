class Todo:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed


class TodoApp:
    def __init__(self):
        self.todos = []
        self.next_id = 1

    def add_task(self, title):
        if not title.strip():
            raise ValueError("Title cannot be empty")
        todo = Todo(self.next_id, title)
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def view_tasks(self):
        return self.todos

    def update_task(self, id, new_title):
        if not new_title.strip():
            raise ValueError("Title cannot be empty")
        for todo in self.todos:
            if todo.id == id:
                todo.title = new_title
                return todo
        raise ValueError(f"Task with id {id} not found")

    def delete_task(self, id):
        for i, todo in enumerate(self.todos):
            if todo.id == id:
                del self.todos[i]
                return todo
        raise ValueError(f"Task with id {id} not found")

    def toggle_complete(self, id):
        for todo in self.todos:
            if todo.id == id:
                todo.completed = not todo.completed
                return todo
        raise ValueError(f"Task with id {id} not found")


def display_menu():
    print("\n--- Todo App ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Complete")
    print("6. Exit")
    print("--------------")


def get_user_choice():
    try:
        choice = int(input("Enter your choice (1-6): "))
        return choice
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
        return None
    except EOFError:
        print("\nExiting due to input error.")
        return 6  # Return exit choice


def run_app():
    app = TodoApp()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            title = input("Enter task title: ")
            try:
                app.add_task(title)
                print(f"Task added successfully!")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == 2:
            tasks = app.view_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Tasks ---")
                for todo in tasks:
                    status = "Completed" if todo.completed else "Pending"
                    print(f"{todo.id}. [{status}] {todo.title}")

        elif choice == 3:
            try:
                id = int(input("Enter task ID to update: "))
                new_title = input("Enter new title: ")
                app.update_task(id, new_title)
                print("Task updated successfully!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception:
                print("Invalid input. Please enter a valid task ID.")

        elif choice == 4:
            try:
                id = int(input("Enter task ID to delete: "))
                app.delete_task(id)
                print("Task deleted successfully!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception:
                print("Invalid input. Please enter a valid task ID.")

        elif choice == 5:
            try:
                id = int(input("Enter task ID to toggle: "))
                todo = app.toggle_complete(id)
                status = "completed" if todo.completed else "pending"
                print(f"Task marked as {status}!")
            except ValueError as e:
                print(f"Error: {e}")
            except Exception:
                print("Invalid input. Please enter a valid task ID.")

        elif choice == 6:
            print("Goodbye!")
            break

        else:
            if choice is not None:  # Only show error if input was actually a number
                print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    run_app()