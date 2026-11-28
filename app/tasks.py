from app.celery_app import celery_app


@celery_app.task
def send_notification(email, title):
    print(f"Уведомление для {email}: создана задача '{title}'")
    return "sent"
