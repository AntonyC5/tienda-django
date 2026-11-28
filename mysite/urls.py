from django.contrib import admin
from django.urls import path
from tienda.views import productos

urlpatterns = [
    path("", productos),
    path("productos/", productos, name="productos"),
    path("admin/", admin.site.urls),
]