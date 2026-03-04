from django.shortcuts import render ,redirect
from django.http import HttpResponse
from adpanel import models
# Create your views here.
def home(request):
    return render(request, "apanel/index.html")
def basic_info(request):
    return render(request, "apanel/basic_info.html")

# profile
def profile(request):
    users = models.AdminInfo.objects.all()
    return render(request, "apanel/profile.html",{"users": users})

def save_profile(request):
    save_data = models.AdminInfo(
        name =request.POST["name"],
        mobile= request.POST["mobile"],
        email=request.POST["email"],
        password = request.POST["password"],
        gender= request.POST["gender"],
        profile = request.FILES.get("profile"),
        logo = request.FILES.get("logo"),
        facebook = request.POST["facebook"],
        instagram = request.POST["instagram"],
        linkedin = request.POST["linkedin"],
        whatsapp = request.POST["whatsapp"],

    )
    save_data.save()
    return HttpResponse("data is received")


def slider(request):
    return render(request,"apanel/slider.html")

def save_slider(request):
    if request.method == "POST":
        save_slider = models.Slider(
            slider_image = request.FILES.get("slider_image"),
            slider_title = request.POST.get("slider_title"),
            slider_dis = request.POST.get("slider_dis")
        )
        save_slider.save()

    return redirect("/slider")