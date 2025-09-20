from django.shortcuts import render
from .models import UserDetail

# Create your views here.
def app_about(request):

    user_detail = UserDetail.objects.all()
    return render(request, "about_page/about_header.html", {"user_detail" : user_detail})