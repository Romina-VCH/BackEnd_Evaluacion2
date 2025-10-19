from django.contrib import admin
#Ingregar models y clase hecha
from .models import Producto

# Registrar models 
admin.site.register(Producto)
