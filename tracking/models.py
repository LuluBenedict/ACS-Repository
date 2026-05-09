from django.db import models
from django.contrib.auth.models import User

class Milestone(models.Model):
    title = models.CharField(max_length=500)
    target_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title