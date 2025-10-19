from django.shortcuts import render
#Importar el model y clase producto
from .models import Producto

#Crear Views
#-----------------------------------------------------------------------------------------------------------------------------------------
def pag_principal(request):
    context = {}
    
    productos_total = Producto.objects.all()
    context ['productos_total'] = productos_total
    
    return render(request, 'pag_principal.html', context)
#-----------------------------------------------------------------------------------------------------------------------------------------

def pag_categoria(request, categoria_nombre):
    context ={}
    
    productos = Producto.objects.filter(categoria=categoria_nombre)
    context["productos"] = productos
    
    return render(request, 'pag_categoria.html', context)


#-----------------------------------------------------------------------------------------------------------------------------------------
def pag_detalle(request, id):
    context = {}
    
    producto = Producto.objects.get(id=id)
    context["producto"] = producto
    return render(request, 'pag_detalle.html', context)
    