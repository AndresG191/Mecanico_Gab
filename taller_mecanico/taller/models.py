from django.db import models

# Create your models here.

class Auto(models.Model):
    propietario = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    placa = models.CharField(max_length=20)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    vin = models.CharField(max_length=50, blank=True)
    notas = models.TextField(blank=True)
    año = models.CharField(max_length=4, blank=True)
    color = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.placa}"

class Servicio(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('terminado', 'Terminado'),
    ]

    auto = models.ForeignKey(Auto, on_delete=models.CASCADE, related_name='servicios')
    fecha = models.DateField(auto_now_add=True)
    descripcion = models.TextField()
    costo = models.DecimalField(max_digits=10, decimal_places=2, default = 0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    kilometraje = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.auto} - {self.fecha}"