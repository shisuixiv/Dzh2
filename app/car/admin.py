from django.contrib import admin
from .models import Car, CarType, CarTransmission
# Register your models here.

register = [ Car, CarType, CarTransmission]
admin.site.register(register)