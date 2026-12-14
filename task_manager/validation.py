from datetime import datetime

def validate_task_title(title):
    if not title.strip():
        print("Task title cannot be empty.")
        return False
    return True
    
def validate_task_description(description):
    if not description.strip():
        print("Task description cannot be empty.")
        return False

    return True
    
def validate_due_date(due_date):
    try:
        date = datetime.strptime(due_date, "%Y-%m-%d")

        if date.strftime("%Y-%m-%d") != due_date:
            print("Use the YYYY-MM-DD date format.")
            return False

        return True

    except ValueError:
        print("Invalid due date. Use YYYY-MM-DD.")
        return False
