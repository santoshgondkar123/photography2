from django.shortcuts import render
from adpanel import models
# Create your views here.
def home(request):
    users = models.AdminInfo.objects.all()
    slider = models.Slider.objects.all()
    obj  ={
        "users": users,
        "slider" : slider,
    }
    return render(request, "web/index.html",obj)

def about(request):
    return render(request , 'web/about.html')

def contact(request):
    return render(request, "web/contact.html")

def services(request):
    return render(request, "web/services.html")

def projects(request):
    return render(request, "web/projects.html")

def blog(request):
    return render(request, "web/blog.html")

def blog_details(request):
    return render(request, "web/blog_details.html")

def elements(request):
    return render(request, "web/elements.html")

