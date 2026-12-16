from django.conf import settings
from django.db import models

class Cultivo(models.Model):
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=100, blank=True)
    fecha_siembra = models.DateField()
    notas = models.TextField(blank=True)
    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cultivos",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["-fecha_siembra"]

    def __str__(self):
        return self.nombre
