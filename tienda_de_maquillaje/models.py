from django.db import models

# Create your models here.

class SkinCare(models.Model):
    id_producto = models.IntegerField()
    marca_producto = models.CharField(max_length=40)
    tipo_producto = models.CharField(max_length=30)
    nombre_producto = models.CharField(max_length=50)
    foto_producto = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_elaboracion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)

class Maquillaje(models.Model):
    id_maquillaje = models.IntegerField()
    marca_maquillaje = models.CharField(max_length=40)
    tipo_maquillaje = models.CharField(max_length=30)
    nombre_maquillaje = models.CharField(max_length=50)
    foto_maquillaje = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_elaboracion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)

