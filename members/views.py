from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import member

def members(request):
    mymembers= member.objects.all().values()
    template = loader.get_template('html.html')
    context= {
        'mymembers' : mymembers,
        }
    return HttpResponse(template.render(context,request))
def details(request, id):
    mymembers = member.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymembers': mymembers,
        }
    return HttpResponse(template.render(context, request)) 

def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())



def my(request):
    return render (request ,my.html)