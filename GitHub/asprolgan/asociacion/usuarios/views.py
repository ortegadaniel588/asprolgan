from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render, reverse
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from django.utils.decorators import method_decorator
from .forms import UsuariosasForm

from .forms import Ingresousuario
from .models import Usuarioas
# Create your views here.

def ViewIngresoPortal(request):

    message = None
    if request.method == 'POST':
        form = Ingresousuario(request.POST)
        if form.is_valid():
            username = request.POST['username']
            password = request.POST['password']
            user = authenticate(username=username, password=password)
            if user is not None and user.is_active:
                if user.is_active:
                    login(request, user)
                    return HttpResponseRedirect('/vistaprincipal')
                else:
                    message = "ya no eres un usuario del sistema"
            else:
                message = "datos de ingreso son incorrectos"
    else:
        form = Ingresousuario()
    return render(request, 'Login.html', {'message': message, 'form': form})


@login_required(login_url=URL_LOGIN)
def cerrarsesion(request):

    logout(request)
    return redirect('/')


class buscarusuario(TemplateView):
    template_name = 'buscarusuarios.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/publico/accesodenegado')
        return super(buscarusuario, self).dispatch(request, *args, **kwargs)



@login_required(login_url=URL_LOGIN)
@permission_required('usuarios.change_usuarioas', login_url=URL_LOGIN)
def buscardocumentousuario(request):

    errors = []
    if 'q' in request.GET:
        q = request.GET['q']
        if not q:
            errors.append('No dejes el campo vacio')
        elif len(q) > 12:
            errors.append('Solo son permitos 12 caracteres')
        else:
            busdoc = Usuarioas.objects.filter(documento=q)
            return render(request, 'datosusuario.html', {'busdoc': busdoc})
    return render(request, 'datosusuario.html', {'errors': errors})


@login_required(login_url=URL_LOGIN)
@permission_required('usuarios.add_usuarioam', login_url=URL_LOGIN)
def guardausuexitoso(request):
    return render(request, 'guardadoexitoso.html',)


class NuevoUsuario(CreateView):
    template_name = 'usuarios_form.html'
    model = Usuarioas
    form_class = UsuariosasForm
    success_url = '/usuarios/guardadoexitoso'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_usuarioam'):
            return redirect('/publico/accesonopermitido')
        return super(NuevoUsuario, self).dispatch(request, *args, **kwargs)


class EditarUsuario(UpdateView):
    template_name='usuarios_form.html'
    model = Usuarioas
    form_class = UsuariosasForm
    success_url = '/usuarios/guardadoexitoso'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_usuarioas'):
            return redirect('/accesonopermitido')
        return super(EditarUsuario, self).dispatch(request, *args, **kwargs)


class buscarusufamilia(TemplateView):
    template_name = 'pfamilia.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/publico/accesodenegado')
        return super(buscarusufamilia, self).dispatch(request, *args, **kwargs)
