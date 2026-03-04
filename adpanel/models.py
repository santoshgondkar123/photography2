from django.db import models

class AdminInfo(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=20)
    gender = models.CharField(max_length=20)

    profile = models.ImageField(upload_to="apanel/", null=True, blank=True)   
    logo = models.ImageField(upload_to="apanel/", null=True, blank=True)

    facebook = models.CharField(max_length=500)
    instagram = models.CharField(max_length=500)
    linkedin = models.CharField(max_length=500)

    whatsapp = models.CharField(max_length=15)

    def __str__(self):
        return self.name

class Slider(models.Model):
    slider_image =models.ImageField(upload_to="static/apanel/",)
    slider_title = models.CharField(max_length=100)
    slider_dis =models.CharField(max_length=300)