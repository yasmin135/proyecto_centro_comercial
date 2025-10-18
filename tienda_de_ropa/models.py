from django.db import models

# Create your models here.

class Camisa(models.Model):
    id_camisa = models.IntegerField()
    categoria_camisa = models.CharField(max_length=50)
    color_camisa = models.CharField(max_length=25)
    precio_camisa = models.IntegerField()
    talla_camisa = models.CharField(max_length=5)
    foto_camisa = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_elaboracion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)

class Bolsos(models.Model):
    id_bolso = models.IntegerField()
    marca_bolso = models.CharField(max_length=50)
    color_bolso = models.CharField(max_length=25)
    precio_bolso = models.IntegerField()
    tamaño_bolso = models.CharField(max_length=20)
    foto_bolso = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_elaboracion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)
