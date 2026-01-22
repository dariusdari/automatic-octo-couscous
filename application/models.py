from django.db import models

# Create your models here.
class app(models.Model):
	name = models.CharField(max_length=255)
	lastname = models.CharField(max_length=255)
	phone =models.IntegerField(null=True)