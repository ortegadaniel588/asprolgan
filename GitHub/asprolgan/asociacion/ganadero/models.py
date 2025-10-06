from django.db import models
from usuarios.models import Usuarioas

# Create your models here.

class ganadero(models.Model):
    PARENTESCO = (
        ('1', 'PADRE'),
        ('2', 'MADRE'),
        ('3', 'HIJO'),
        ('4', 'HIJA'),
    )
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    estado = models.BooleanField('Jefe de hogar', default=True)
    estadoasociado = models.BooleanField('Jefe de hogar', default=True)

    def __str__(self):
        return self.usuario

    class Meta:
        ordering = ["id"]