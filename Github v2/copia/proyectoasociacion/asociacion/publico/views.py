from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required, permission_required
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView


class Vistapublica(TemplateView):
    template_name = 'index.html'


class Accesodenegado(TemplateView):
    template_name = 'accesodenegado.html'


class Vistaprincipal(TemplateView):
    template_name = 'vistaprincipal.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        return super(Vistaprincipal, self).dispatch(request, *args, **kwargs)




