from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserData(models.Model):
    """
    Model to store data submitted by users.
    This data will be publicly viewable but only editable by admins.
    """
    title = models.CharField(max_length=200)
    content = models.TextField()
    author_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    created_date = models.DateTimeField(default=timezone.now)
    updated_date = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_date']