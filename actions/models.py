from django.db import models

# Create your models here.

class actions(models.Model):
    todo = models.CharField(max_length=100, unique=True)
    discription = models.CharField(max_length=100, null=True)

    is_periodic = models.BooleanField(default=False)
    periodic = models.TimeField(null=True)

    completed = models.BooleanField(default=False)
    complition = models.DateTimeField(null=True)

    created_at = models.DateTimeField(auto_now_add=True)



