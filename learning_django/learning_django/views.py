from django.http import HttpResponse
from django.shortcuts import render
from about.models import UserDetail

def home(request):
    # return HttpResponse("Hello, world! this is my home page")
    return render(request, "index.html")

def about(request):
    # return HttpResponse("This is about screen")
    return render(request, 'about_page.html')

def contact(request):
    # return HttpResponse("This is contact screen")
    user_detail = UserDetail.objects.all()
    return render(request, 'contact_page.html', {"user_detail": user_detail})