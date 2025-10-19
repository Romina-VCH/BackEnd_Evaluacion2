from django.db import models

# Creacion de models para la tienda Ecommerce
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.PositiveIntegerField()
    stock = models.PositiveIntegerField()
    #Detalle de producto
    descripcion = models.TextField()
    imagenes = models.CharField(max_length=255)
    #Agregar categoria
    categoria = models.CharField(max_length=100)

    #Como se vera en admin
    def __str__(self):
        return self.nombre
