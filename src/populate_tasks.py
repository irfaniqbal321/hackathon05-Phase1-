from src import services, utils
from datetime import datetime, timedelta

def populate():
    print("Populating 15 random tasks...")
    
    tasks_data = [
        ("Buy groceries", "high", "food,shopping", "today"),
        ("Finish project report", "high", "work,deadline", "tomorrow"),
        ("Call Mom", "medium", "personal", None),
        ("Gym workout", "medium", "health", "today"),
        ("Read a book", "low", "hobby", "next week"),
        ("Water the plants", "low", "home", "in 2 days"),
        ("Pay electricity bill", "high", "finance", "next Monday"),
        ("Team meeting", "medium", "work", "Wednesday at 2pm"),
        ("Update portfolio", "medium", "career", None),
        ("Doctor appointment", "high", "health", "Friday"),
        ("Buy birthday gift", "medium", "personal,shopping", "next month"),
        ("Clean the garage", "low", "home", "Saturday"),
        ("Learn Python decorators", "medium", "study,coding", "tonight"),
        ("Plan weekend trip", "low", "travel", "Thursday"),
        ("Fix leaky faucet", "medium", "home,repair", None)
    ]

    for desc, prio, tags, due in tasks_data:
        tag_list = tags.split(",") if tags else []
        due_date = utils.parse_date(due) if due else None
        services.add_task(desc, priority=prio, tags=tag_list, due_date=due_date)
    
    print("Successfully added 15 tasks.")

if __name__ == "__main__":
    populate()
