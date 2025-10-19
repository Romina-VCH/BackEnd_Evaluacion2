from django.urls import path
from . import views

urlpatterns = [
    path("", views.pag_principal, name="pag_principal"), #Aqui se mostrara todo los productos
    path("categoria/<str:categoria_nombre>/", views.pag_categoria, name="pag_categoria"), #Muestrara los prodcutos de cierta categoria
    path("pag_detalle/<int:id>/", views.pag_detalle, name="pag_detalle") #Un producto en especifico
]