from celery import shared_task
from actions.services import ActionTasksServices, Emails


from celery import shared_task

@shared_task
def get_unfinished_tasks():
    try:
        task_lists = ActionTasksServices.tasks_not_completed()

        if not task_lists:
            Emails.good_job_no_task_left()
            return "No tasks left"

        Emails.get_days_uncompleted_emails(task_lists)
        return "Unfinished tasks email sent"

    except Exception as e:
        print(e)
        return str(e)