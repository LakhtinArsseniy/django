from django.db import models
from core.models import TimeStampModelMixin
from django.contrib.auth.models import User 

class Post(TimeStampModelMixin):
    content = models.TextField()
    user = models.ForeignKey(User, on_delete= models.CASCADE)

