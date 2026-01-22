from django.urls import path
from . import views

urlpatterns =[
	path('',views.mainpage,name='mainpage'),
	path('my/', views.my, name='my'),
	
	path('example/',views.lens,name='example'),
	path('new/',views.new,name='new'),
	path('aqua/',views.aqua,name='app'),
	path('aqua/detail/<int:id>',views.detail,name='detail')
]