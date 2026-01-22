from django.urls import path
from . import views
urlpatterns=[
    #path('temples/',views.calls,name='calls'),
    path('temple/',views.temple , name='temple'),
    path('viewss/',views.viewss,name='viewss'),
     ]