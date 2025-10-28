from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    company_name = models.CharField(max_length=255, blank=True, default="")
    # futur: siret, phone, roles, etc.
    def __str__(self):
        return self.username
