from django.db import models

from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    def __str__(self):
        return self.username


class UserprofileModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, null=True,related_name="profile_user")
    age = models.PositiveIntegerField(null= True)
    gender = models.CharField(choices=[
        ('male', 'male'),
        ('female', 'female'),
    ], max_length=50, null= True)
    height = models.FloatField(null= True, help_text=" Height in cm")
    weight = models.FloatField(null= True, help_text=" Weight in kg")

    def __str__(self):
        return self.user.get_full_name()


class DailyCaloryConsume(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True, related_name="user_daily_consumed_calorie")
    item_name = models.CharField(max_length=150, null= True)
    calorie_consumed = models.FloatField(null= True)
    date = models.DateField(null=True)
    
    def __str__(self):
        return self.item_name
