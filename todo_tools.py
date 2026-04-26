import json
import os

class ToDoManager:
    def __init__(self, filename='todo_list.json'):
        self.filename = filename
        self.current_abs_path = os.path.abspath(self.filename)
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                self.tasks = json.load(f)
        else:
            self.tasks = []

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, task_description):
        task = {
            "id": len(self.tasks) + 1,
            "task": task_description,
            "status": "pending"
        }
        self.tasks.append(task)
        self.save_tasks()
        return f"Added task: '{task_description}' (ID: {task['id']})"

    def update_task(self, task_id, new_description=None, status=None):
        for task in self.tasks:
            if task['id'] == int(task_id):
                if new_description:
                    task['task'] = new_description
                if status:
                    task['status'] = status
                self.save_tasks()
                return f"Updated task {task_id}"
        return f"Task {task_id} not found"

    def delete_task(self, task_id):
        for i, task in enumerate(self.tasks):
            if task['id'] == int(task_id):
                removed = self.tasks.pop(i)
                self.save_tasks()
                return f"Deleted task: '{removed['task']}'"
        return f"Task {task_id} not found"

    def list_tasks(self):
        if not self.tasks:
            return "Your To-Do list is currently empty."
        
        result = "Current To-Do List:\n"
        for task in self.tasks:
            result += f"- [{task['id']}] {task['task']} ({task['status']})\n"
        return result
