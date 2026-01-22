from django.shortcuts import render
from django.http import HttpResponse 
from django.template import loader
from .models import app
# Create your views here.


def mainpage(request):
	return HttpResponse('this is the main page of this website')



def aqua(request):
	values = app.objects.all().values()
	template = loader.get_template('aqua.html')
	context={ "values" : values}
	return HttpResponse(template.render(context,request))

def lens(request):
	return render(request,'ex.html')


def my(request):
	template = loader.get_template('my.html')
	return HttpResponse(template.render())

def new(request):
	#today=datetime.datetime.now().date()
	return render(request,'new.html')

	

def detail(request, id):
  value = app.objects.get(id=id)
  template = loader.get_template('detail.html')
  context = {
    'value': value,
  }
  return HttpResponse(template.render(context, request))