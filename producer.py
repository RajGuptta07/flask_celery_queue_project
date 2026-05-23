from worker import process_item

def send_to_queue(data):

    process_item.delay(data)

    print("Task sent to Celery")