from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    bio = models.TextField()
    phone = models.CharField(max_length=20)
    avatar = models.ImageField(upload_to='avatars/')  # media/avatars folder

    def __str__(self):
        return self.name

