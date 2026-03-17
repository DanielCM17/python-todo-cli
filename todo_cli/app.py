from .storage import load_state, save_state
from .task_service import create_task, delete_task
import json

def main():
    valid_commands = ["add", "view", "delete", "exit"]
    
    try:
        all_tasks = load_state()
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        all_tasks = []
        # create state file in the case it does not exist
        save_state(all_tasks)
    
    while True:
        print("Commands:", ", ".join(valid_commands))
        user_command = input(">>  ").lower()
        
        if user_command == "exit":
            break
          
        elif user_command == "add":
            name = input("Task name: ")
            description = input("Description: ")
        
            task = create_task(name, description)
            all_tasks.append(task)
            save_state(all_tasks)
        
        elif user_command == "view":
            if not all_tasks:
                print("No tasks yet.\n")
            else:
                for task in all_tasks:
                    print(f"ID: {task.id} \n Name: {task.name} \n Description: {task.description}")
        
        elif user_command == "delete":
            task_id = input("Task id: ")
            if delete_task(all_tasks, task_id):
                save_state(all_tasks)
                print("*Deleted successfully\n")
            else:
                print("Task not found\n")