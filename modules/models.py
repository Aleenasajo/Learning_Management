

# Create your models here.
from django.db import models
from course.models import Courses


class Module(models.Model):
    
    course = models.ForeignKey(Courses,on_delete=models.CASCADE,related_name='modules')

    title = models.CharField(max_length=200)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title