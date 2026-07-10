from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('listener', 'Listener'),
        ('curator', 'Curator'),
    ]
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='listener',
        help_text="Ruolo dell'utente all'interno della piattaforma"
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"