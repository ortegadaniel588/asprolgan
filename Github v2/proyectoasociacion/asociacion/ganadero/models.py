from django.db import models
from datetime import date
from datetime import datetime
from django.core.validators import RegexValidator
from usuarios.models import Usuarioas
from administracion.models import Acopio,Operador,Tesorera



# Create your models here.
class Ganadero(models.Model):
    ASOCIADO = (
        ('1', 'SI'),
        ('2', 'NO'),
    )
    ESTADO = (
        ('1', 'ACTIVO'),
        ('2', 'INACTIVO'),

    )
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    estado =models.CharField('ACTIVO', default=1, max_length=1, choices=ESTADO)
    estadoasociado = models.CharField('ASOCIADO', default=1, max_length=1, choices=ASOCIADO)
    acopio = models.ManyToManyField(Acopio)

    def __str__(self):
        return self.usuario

    class Meta:
        ordering = ["id"]


class Registroleche(models.Model):
    ALCOHOL = (
        ('1', 'APTA'),
        ('2', 'NO APTA'),
    )
    MASTITIS = (
        ('1', 'APTA'),
        ('2', 'NO APTA'),
    )
    ganadero = models.ForeignKey(Ganadero, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    cantidad = models.FloatField('Cantidad De leche', default=False)
    pruebaalchol = models.CharField('ACTIVO', default=1, max_length=1, choices=ALCOHOL)
    pruebamastitis = models.CharField('ACTIVO', default=1, max_length=1, choices=MASTITIS)
    pruebareductasa = models.BooleanField('Prueba rectaza', default=False)
    fechaentrega = models.DateField('Fecha de Entrega', null=True,default=date.today)
    resulreductasa = models.CharField(max_length=50, null=True, blank=True)
    pago = models.BooleanField('pago', default=False)

    def __str__(self):
        return self.pruebaalchol

    class Meta:
        ordering = ["id"]


class Entregaleche(models.Model):
    operador = models.ForeignKey(Operador, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    fechaentrega = models.DateField('Fecha de Entrega', null=True, default=date.today)
    medidaregla = models.FloatField('Medida de la  regla', default=False)
    cantidad = models.FloatField('Cantidad De leche', default=False)
    nombreconductor = models.CharField(max_length=200)
    documento = models.CharField(max_length=12, db_index=True,
                                 validators=[
                                     RegexValidator(
                                         regex='^[0123456789I]*$',
                                         message='Solo NúMEROS',
                                     )
                                 ])
    telefono = models.CharField("Teléfono", default="999999999999", max_length=12)
    placavehiculo = models.CharField("Placa del vehiculo", max_length=12)

    def __str__(self):
        return self.nombreconductor

    class Meta:
        ordering = ["id"]


class Pagosleche(models.Model):
    tesorera = models.ForeignKey(Tesorera, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT)
    ganadero = models.ForeignKey(Ganadero, on_delete=models.PROTECT)
    fechapago = models.DateField('Fecha de pago',default=date.today)
    valorlitro = models.FloatField('Valor Litro', null=True)
    descuento = models.FloatField('Valor descuento', null=True)
    totallitros = models.FloatField('Total De leche', null=True)
    pagototal = models.FloatField('pago De total', null=True)
    idregistroleche = models.TextField('id leche', null=True)
    descripcion = models.TextField('descripcion', null=True)
    total=models.FloatField('Total', null=True)
    consecutivo=models.IntegerField(null=True)

    def __str__(self):
        return self.ganadero

    class Meta:
        ordering = ["id"]


class Ganaderoruv(models.Model):
    ganadero = models.ForeignKey(Ganadero, on_delete=models.PROTECT)
    acopio = models.ForeignKey(Acopio, on_delete=models.PROTECT , null=True)
    certificado = models.FileField(upload_to='GANADERO/RUV/', default='GANADERO/RUV/SINDATOS.pdf')
    fecha = models.DateField('Fecha de registro ', default=date.today)
    fecharuv = models.DateField('Fecha del ruv',null=True)
    validar = models.BooleanField('aprovar', default=False)
    vencimiento = models.CharField("Vencimiento", max_length=2, null=True)

