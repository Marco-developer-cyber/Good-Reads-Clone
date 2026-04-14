from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    picture = models.ImageField(upload_to='images/',default='default.jpg', null=True, blank=True)

    class Meta:
        db_table = 'auth_users'