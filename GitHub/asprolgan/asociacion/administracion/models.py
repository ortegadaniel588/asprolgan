from django.db import models
from django.core.validators import RegexValidator
from usuarios.models import  Municipio ,Usuarioas

# Create your models here.


class Asociacion(models.Model):
    municipio_id = models.ForeignKey(Municipio, on_delete=models.PROTECT)
    codigo = models.CharField(max_length=50)
    nombre = models.CharField(max_length=50,
                               validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYUSCULAS')])
    nit = models.CharField(max_length=50)
    direccion = models.CharField(max_length=50)


    def __str__(self):
        return self.nombre

    class Meta:
        ordering = ["id"]


class Presidente(models.Model):
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    asociacion = models.ForeignKey(Asociacion, on_delete=models.PROTECT)
    estadoactivo = models.BooleanField('Activo', default=True)
    ano= models.CharField(max_length=50)

    def __str__(self):
        return self.ano

    class Meta:
        ordering = ["id"]


class Vereda(models.Model):
    municipio_id = models.ForeignKey(Municipio, on_delete=models.PROTECT)
    codigovereda = models.CharField(max_length=50,
                                    validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYUSCULAS')])
    nombrevereda = models.CharField(max_length=50,
                              validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYUSCULAS')])

    def __str__(self):
        return self.nombrevereda

    class Meta:
        ordering = ["id"]


class Acopio(models.Model):
    asociacion = models.ForeignKey(Asociacion, on_delete=models.PROTECT)
    vereda = models.ForeignKey(Vereda, on_delete=models.PROTECT)
    nombreacopio = models.CharField(max_length=50,
                              validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYUSCULAS')])
    descripcion = models.TextField()

    def __str__(self):
        return self.nombreacopio

    class Meta:
        ordering = ["id"]


class Secretaria(models.Model):
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    estadoactivo = models.BooleanField('Activo', default=True)
    ano = models.CharField(max_length=50)

    def __str__(self):
        return self.ano

    class Meta:
        ordering = ["id"]


class Operador(models.Model):
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    estadoactivo = models.BooleanField('Activo', default=True)
    ano = models.CharField(max_length=50)

    def __str__(self):
        return self.ano

    class Meta:
        ordering = ["id"]


class Suplente_operador(models.Model):
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    estadoactivo = models.BooleanField('Activo', default=True)
    ano = models.CharField(max_length=50)

    def __str__(self):
        return self.ano

    class Meta:
        ordering = ["id"]


class Tesorera(models.Model):
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    estadoactivo = models.BooleanField('Activo', default=True)
    ano = models.CharField(max_length=50)

    def __str__(self):
        return self.ano

    class Meta:
        ordering = ["id"]
