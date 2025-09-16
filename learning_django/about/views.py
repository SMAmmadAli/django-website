from django.shortcuts import render

# Create your views here.
def app_about(request):
    return render(request, "about_page/about_header.html")