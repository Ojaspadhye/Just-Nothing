from actions.models import (actions)
from django.db import transaction
from django.utils import timezone
from django.core.mail import EmailMessage
from django.conf import settings
import logging



class ActionServices:
    @classmethod
    def action_create(cls, data):
        try:
            todo = data["todo"]
            discription = data["discription"]
            complition = data["complition"]
            is_periodic = data["is_periodic"]

            with transaction.atomic():
                action = actions.objects.create(
                    todo=todo,
                    discription=discription,
                    complition=complition
                )

                return {
                    "id": action.id,
                    "information": {
                        "title": action.todo,
                        "discription": action.discription,
                        "date": action.created_at
                    },
                    "periodic": {
                        "is_periodic": action.is_periodic,
                        "time": action.periodic
                    },
                    "status": {
                        "completed": action.completed,
                        "completion_date": action.complition
                    }
                }
        
        except ValueError as e:
            raise f"{e}"
        
        except Exception as e:
            print(e)


    @classmethod
    def get_actions(cls, params):
        todo = params.get("todo")
        periodic = params.get("p")

        query_set = actions.objects.order_by("created_at")

        if todo:
            query_set = query_set.filter(todo__iexact=todo)

        if periodic == "1":
            query_set = query_set.filter(is_periodic=True)

        return query_set
    

    @classmethod
    def update_actions(cls, data, pk):
        todo = data.get("todo")
        discription = data.get("discription")
        complition = data.get("complition")
        is_periodic = data.get("is_periodic")
        periodic = data.get("periodic")

        try:
            action = actions.objects.filter(id=pk).first()
            if not action:
                raise actions.DoesNotExist
            
            if todo:
                action.todo = todo

            if discription:
                action.discription = discription

            if complition:
                action.complition = complition

            if is_periodic:
                action.is_periodic=is_periodic
            
            if periodic:
                action.periodic=periodic

            action.save()

            return {
                "id": action.id,
                "information": {
                    "title": action.todo,
                    "discription": action.discription,
                    "date": action.created_at
                },
                "periodic": {
                    "is_periodic": action.is_periodic,
                    "time": action.periodic
                },
                "status": {
                    "completed": action.completed,
                    "completion_date": action.complition
                }
            }
        
        except Exception:
            raise Exception("Somthing went wrong internally")
        
    
    @classmethod
    def delete_actions(cls, pk):
        try:
            action = actions.objects.filter(id=pk).first()
            if not action:
                raise actions.DoesNotExist
            
            action.delete()
            return {
                "message": f"action {pk} deleted"
            }
        
        except Exception:
            raise Exception



class ActionTasksServices:
    @staticmethod
    def tasks_not_completed():
        try:
            queryset = actions.objects.filter(
                completed=False,
                complition__date=timezone.now().date()
            )

            task_list = []
            for item in queryset:
                task_list.append(item.todo)
            print(task_list)
            return(task_list)

        except Exception as e:
            return e



class Emails:
    @staticmethod
    def get_days_uncompleted_emails(task_list):
        email = EmailMessage(
            subject=f"Hey, we couldn't complete {len(task_list)} tasks today!",
            body="The following tasks are pending:\n\n" + "\n".join(task_list),
            from_email=settings.EMAIL_HOST_USER,
            to=["ojaspadhye@gmail.com"]
        )
        email.send()

    @staticmethod
    def good_job_no_task_left():
        email = EmailMessage(
            subject="Congratulations!! No tasks left today 🎉",
            body="You did a great job completing all tasks!",
            from_email=settings.EMAIL_HOST_USER,
            to=["ojaspadhye@gmail.com"]
        )
        email.send()


