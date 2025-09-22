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
    

class UserProfile(models.Model):
    user = models.OneToOneField(UserDetail, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.user.user_name} Profile"
    

class Post(models.Model):
    user = models.ForeignKey(UserDetail, on_delete=models.CASCADE, related_name= "post")
    title = models.CharField(max_length=100)
    content = models.TextField()
    create_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} by {self.user.user_name}"