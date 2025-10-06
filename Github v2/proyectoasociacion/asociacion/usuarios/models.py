from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import RegexValidator

# Create your models here.


class UserManager(BaseUserManager):

    def _create_user(self, username, email, password, is_staff, is_superuser, **extra_fields):
        if not email:
            raise ValueError('El correo es obligatorio')
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, is_active=True, is_staff=is_staff, is_superuser=is_superuser,
                          **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, username, email, password=None, **extra_fields):
        return self._create_user(username, email, password, False, False, **extra_fields)

    def create_superuser(self, username, email, password, **extra_fields):
        return self._create_user(username, email, password, True, True, **extra_fields)


class Pais(models.Model):

    codigopais = models.IntegerField( null=True)
    despais = models.CharField(max_length=30,
                                validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYÚSCULAS')])

    def __str__(self):
        return self.despais

    class Meta:
        ordering = ["despais"]


class Departamento(models.Model):

    codigodepto = models.CharField(max_length=2, null=True)
    descripciondepto = models.CharField(max_length=30,
                                validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYÚSCULAS')])
    pais = models.ForeignKey(Pais,default=1, on_delete=models.PROTECT)


    def __str__(self):
        return self.descripciondepto

    class Meta:
        ordering = ["descripciondepto"]


class Municipio(models.Model):

    codigomunicipio = models.CharField(max_length=3, null=True)
    desmunicipio = models.CharField(max_length=50,
                               validators=[RegexValidator(regex='^[A-Z ]*$', message='Solo MAYÚSCULAS')])
    departamento = models.ForeignKey(Departamento, on_delete=models.PROTECT)

    def __str__(self):
        return self.desmunicipio

    class Meta:
        ordering = ["id"]


class Usuarioas(AbstractBaseUser, PermissionsMixin):

    GENERO = (
        ('1', 'FEMENINO'),
        ('2', 'MASCULINO'),
        ('3', 'OTRO')

    )

    TIPODOCUMENTO = (
        ('1', 'CC'),
        ('2', 'TI'),
        ('3', 'RC'),
        ('4', 'SI'),
        ('5', 'CE'),
        ('6', 'PA'),
    )

    ESTADOCIVIL = (
        ('1', 'CASAD(@)'),
        ('2', 'UNION LIBRE'),
        ('3', 'SOLTER(@)'),
        ('4', 'VIUD(@)'),
        ('5', 'SEPARAD(@)'),
        ('6', 'DIVORSIAD(@)'),
        ('7', 'SIN DATO'),
    )
    username = models.CharField('Nombre de usuario * ', max_length=50, unique=True)
    email = models.EmailField('Correo electrónico', max_length=50, blank=True, null=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    tipodocumento = models.CharField('Tipo documento * ', default=1, max_length=1, choices=TIPODOCUMENTO)
    documento = models.CharField(max_length=12, unique=True, db_index=True,
                                 validators=[
                                            RegexValidator(
                                                regex='^[0123456789I]*$',
                                                message='Solo números',
                                            )
                                     ])
    genero = models.CharField('Género * ', max_length=2, default=1, choices=GENERO)
    estadocivil = models.CharField('Estado civil', default=1, max_length=1, choices=ESTADOCIVIL)
    apellido1 = models.CharField('Primer apellido * ', max_length=25, validators=[
                                                                RegexValidator(
                                                                    regex="^[A-Z' \xD1]*$",
                                                                    message='Solo MAYUSCULAS',
                                                                )
                                                                ])
    apellido2 = models.CharField('Segundo apellido', blank=True, null=True, max_length=25, validators=[
                                                                RegexValidator(
                                                                    regex="^[A-Z' \xD1]*$",
                                                                    message='Solo MAYUSCULAS',
                                                                )
                                                                ])
    nombre1 = models.CharField('Primer nombre * ', max_length=25, validators=[
                                                                RegexValidator(
                                                                    regex="^[A-Z' \xD1]*$",
                                                                    message='Solo MAYUSCULAS',
                                                                )
                                                                ])
    nombre2 = models.CharField('Segundo nombre', blank=True, null=True, max_length=25, validators=[
                                                                RegexValidator(
                                                                    regex="^[A-Z' \xD1]*$",
                                                                    message='Solo MAYUSCULAS',
                                                                )
                                                                ])

    fechanacimieto = models.DateField('Fecha de nacimiento * ', null=True)

    direccion = models.CharField('Dirección', max_length=20, default="SIN DATO")
    municipio = models.ForeignKey(Municipio, default=1, on_delete=models.PROTECT)
    telefono = models.CharField("Teléfono móvil 1", max_length=12, blank=True, null=True)
    celular = models.CharField("Teléfono móvil 2",  max_length=10, blank=True, null=True)

    val = models.IntegerField(default=0)

    objects = UserManager()

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def get_full_name(self):
        pass

    def get_short_name(self):
        return self.username

    class Meta:
        ordering = ["id"]


class Codigofamilia(models.Model):

    codigofamilia = models.CharField(max_length=3)

    def __str__(self):
        return self.codigofamilia

    class Meta:
        ordering = ["id"]


class Familia(models.Model):
    PARENTESCO = (
        ('1', 'PADRE'),
        ('2', 'MADRE'),
        ('3', 'HIJO'),
        ('4', 'HIJA'),
    )
    codfamilia =models.ForeignKey(Codigofamilia, on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuarioas, on_delete=models.PROTECT)
    parentesco = models.CharField('Parentesco', max_length=2, default=1, choices=PARENTESCO)
    jefehogar = models.BooleanField('Jefe de hogar', default=False)

    def __str__(self):
        return self.parentesco

    class Meta:
        ordering = ["id"]