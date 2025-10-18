from django.db import models

# Create your models here.

class Botas(models.Model):
    id_bota = models.IntegerField()
    categoria_bota = models.CharField(max_length=50)
    color_bota = models.CharField(max_length=25)
    precio_bota = models.IntegerField()
    talla_bota = models.CharField(max_length=5)
    foto_bota = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_fabricacion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)

class Tenis(models.Model):
    id_tenis = models.IntegerField()
    categoria_tenis = models.CharField(max_length=50)
    color_tenis = models.CharField(max_length=25)
    precio_tenis = models.IntegerField()
    talla_tenis = models.CharField(max_length=5)
    foto_tenis = models.CharField()
    descripcion = models.CharField(max_length=250)
    fecha_de_fabricacion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)
