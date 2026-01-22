from django.shortcuts import render
from django.http import HttpResponse
from .models import Example

# Create your views here.

#def calls(request):
   # return render(request,"templesdata.html")

def temple(request):
    #temple = Example.objects.all()
    return render(request,'example.html')

def viewss(request):
   return HttpResponse('this is views page')