import json

def load_tasks():
    try:                                   
        with open("tasks.json") as file:   
            return json.load(file)         
    except FileNotFoundError:               
        return []                           

tasks = load_tasks()                       

def add_tasks(task_list):                  
    for task in task_list: 
        task = task.strip()
        if task != "":
            tasks.append(task)             
    print("Tasks added successfully!")   

def save_tasks ():
    with open('tasks.json', 'w') as f:
        json.dump(tasks, f)

in_task = input("Enter tasks separated by commas: ")
add_tasks(in_task.split(','))
save_tasks()
print("Current tasks:", tasks)