from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuarioas

# Register your models here.
class UserAdmin(UserAdmin):

    fieldsets = (
        ('Usuario', {'fields': ('username', 'password')}),
        ('Informacion personal', {'fields': ('first_name', 'last_name', 'tipodocumento', 'documento', 'apellido1', 'apellido2',
                                             'nombre1', 'nombre2', 'genero', 'fechanacimieto')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')})
    )


admin.site.register(Usuarioas, UserAdmin)
