from django.contrib import admin

from .models import UserDetail

# Register your models here.


# admin.site.register(UserDetail)

from django.contrib import admin
from .models import UserDetail, UserProfile, Post


@admin.register(UserDetail)
class UserDetailAdmin(admin.ModelAdmin):
    list_display = ("user_name", "user_age", "user_gender", "user_dob")
    search_fields = ("user_name", "user_gender")
    list_filter = ("user_gender",)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone_number")
    search_fields = ("user__user_name", "phone_number")


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "create_at")
    search_fields = ("title", "user__user_name")
    list_filter = ("create_at",)
