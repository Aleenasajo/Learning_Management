from django.db import models

# Create your models here.
from accounts.models import TrainerProfile


class Courses(models.Model):

    trainer = models.ForeignKey(TrainerProfile,on_delete=models.CASCADE,related_name='courses')

    title = models.CharField(max_length=200)

    description = models.TextField()

    duration = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title

