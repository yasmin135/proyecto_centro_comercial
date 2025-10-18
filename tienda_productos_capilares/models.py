from django.db import models

# Create your models here.

class Shampoos(models.Model):
    id_shampoo = models.IntegerField()
    marca_shampoo = models.CharField(max_length=60)
    nombre_shampoo = models.CharField(max_length=60)
    descripcion = models.CharField(max_length=250)
    precio_shampoo = models.IntegerField()
    foto_shampoo = models.CharField()
    fecha_de_elaboracion = models.DateField()
    pais_origen = models.CharField(max_length=30)
    stock = models.IntegerField()
    codigo_de_barras = models.CharField(max_length=10)