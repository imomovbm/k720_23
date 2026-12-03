from django.db import models

# Create your models here.
from django.contrib.auth.models import User
 
class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('superadmin', 'SuperAdmin'),
        ('user', 'Foydalanuvchi'),
    ]
    user = models.OneToOneField(
        User, on_delete=models.CASCADE)
    phone = models.CharField(
        max_length=30, blank=True, null=True)
    role = models.CharField(
        max_length=20, choices=ROLE_CHOICES, default='user')
 
    def __str__(self):
        rol = self.get_role_display()
        return f"{self.user.username} : {rol}"
