import uuid

def create_task(name, description):
    return {
        "id": str(uuid.uuid4()),
        "name": name,
        "description": description
    }

def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False