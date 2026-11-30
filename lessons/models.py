

# Create your models here.
from django.db import models
from modules.models import Module


class Lesson(models.Model):

    module = models.ForeignKey(Module,on_delete=models.CASCADE,related_name='lessons')

    title = models.CharField(max_length=200)

    content = models.TextField(blank=True,null=True)

    video_url=models.URLField(blank=True,null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title