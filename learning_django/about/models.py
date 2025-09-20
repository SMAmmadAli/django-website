from django.db import models
from django.utils import timezone

# Create your models here.

class UserDetail(models.Model):
    GENDER_TYPE = [
        ('ML',"Male"),
        ('FL',"Female"),
        ("OT","Other")
    ]
    user_name = models.CharField(max_length=50)
    user_age = models.IntegerField(default=0)
    user_image = models.ImageField(upload_to='users/', null=True, blank=True)
    user_height = models.FloatField(null= True, blank=True  )
    user_dob = models.DateTimeField(default= timezone.now)
    user_gender = models.CharField(max_length=6, choices=GENDER_TYPE)

    def __str__(self):
        return self.user_name   