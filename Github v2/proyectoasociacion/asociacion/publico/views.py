from itertools import count
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group,PermissionsMixin
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView
from usuarios.models import Usuarioas


class Vistapublica(TemplateView):
    template_name = 'index.html'


class Accesodenegado(TemplateView):
    template_name = 'accesodenegado.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        return super(Accesodenegado, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Accesodenegado, self).get_context_data(**kwargs)
        iduser = self.request.user.id
        context['rol'] = Group.objects.filter(user=iduser)
        rol = Group.objects.filter(user=iduser)
        context['usuario'] = Usuarioas.objects.get(id=iduser)
        ganadero = 0
        tesorero = 0
        secretaria = 0
        presidente = 0
        operador = 0
        for roll in rol:
            if roll.name == 'GANADERO':
                ganadero = 1
            if roll.name == 'TESORERO':
                tesorero = 1
            if roll.name == 'PRESIDENTE':
                presidente = 1
            if roll.name == 'SECRETARIA':
                secretaria = 1
            if roll.name == 'OPERADOR':
                operador = 1

        context['GANADERO'] = ganadero
        context['TESORERO'] = tesorero
        context['PRESIDENTE'] = presidente
        context['SECRETARIA'] = secretaria
        context['OPERADOR'] = operador

        return context




class Vistaprincipal(TemplateView):
    template_name = 'vistaprincipal.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        return super(Vistaprincipal, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Vistaprincipal, self).get_context_data(**kwargs)
        iduser = self.request.user.id
        context['rol'] = Group.objects.filter(user=iduser)
        rol = Group.objects.filter(user=iduser)
        context['usuario'] = Usuarioas.objects.get(id=iduser)
        ganadero=0
        tesorero=0
        secretaria=0
        presidente=0
        operador=0
        for roll in rol :
            if roll.name == 'GANADERO':
                ganadero=1
            if roll.name == 'TESORERO':
                tesorero = 1
            if roll.name == 'PRESIDENTE':
                presidente = 1
            if roll.name == 'SECRETARIA':
                secretaria = 1
            if roll.name == 'OPERADOR':
                operador = 1

        context['GANADERO']=ganadero
        context['TESORERO']=tesorero
        context['PRESIDENTE']=presidente
        context['SECRETARIA']=secretaria
        context['OPERADOR']=operador


        return context




