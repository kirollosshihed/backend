tasks = []

def add_tasks(task_list):                  
    for task in task_list: 
        task = task.strip()
        if task != "":
            tasks.append(task)             
    print("Tasks added successfully!")   

in_task = input("Enter tasks separated by commas: ")
add_tasks(in_task.split(','))
print("Current tasks:", tasks)