from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, world! this is my home page")
    return render(request, "index.html")

def about(request):
    # return HttpResponse("This is about screen")
    return render(request, 'about_page.html')

def contact(request):
    # return HttpResponse("This is contact screen")
    return render(request, 'contact_page.html')