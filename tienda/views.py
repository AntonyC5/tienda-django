from django.shortcuts import render
from .models import Producto


def productos(request):
    lista = Producto.objects.order_by("nombre")
    return render(request, "tienda/productos.html", {"productos": lista})