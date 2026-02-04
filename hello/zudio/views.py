from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def hello(request):
    return HttpResponse("This is Day 1 page!")

def hai(request):
    return render(request,"reg.html")

