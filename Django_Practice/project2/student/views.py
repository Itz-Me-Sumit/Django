from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

def home(request):
    return HttpResponse("<h1/>Home Page</h1>")

def index(request):
    return HttpResponse("<h1/>this is index page</h1>")

def about(request):
    return HttpResponse("<h1/>About Section</h1>")

def contact(request):
    return HttpResponse("<h1/>Contact Here</h1>")


