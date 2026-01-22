from django.contrib import admin
from .models import member
# Register your models here.

class memberadmin(admin.ModelAdmin):
    list_display= ("firstname","lastname","phone")

admin.site.register(member,memberadmin)