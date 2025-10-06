from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render, reverse
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView,ListView
from django.utils.decorators import method_decorator
from django.db import connection
from collections import namedtuple
from .forms import UsuariosasForm
from django.contrib.messages.views import SuccessMessageMixin
from .forms import Ingresousuario,CodigofamiliaForm,FamiliaForm
from .models import Usuarioas,Codigofamilia,Familia
from ganadero.models import Ganadero
from administracion.models import Secretaria
from django.contrib.auth.models import Group,PermissionsMixin
# Create your views here.



def namedtuplefetchall(cursor):
    desc = cursor.description
    nt_result = namedtuple('Result', [col[0] for col in desc])
    return [nt_result(*row) for row in cursor.fetchall()]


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
                    message = "Ya no eres un usuario del sistema"
            else:
                message = "El usuario o la contraseña son incorrectos"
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
            return redirect('/accesodenegado')
        return super(buscarusuario, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusuario, self).get_context_data(**kwargs)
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
        iduser = self.request.user.id
        context['rol'] = Group.objects.filter(user=iduser)
        return context


class buscardocumentousuario(TemplateView):
    template_name = 'datosusuario.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_usuarioas'):
            return redirect('/accesonopermitido')
        return super(buscardocumentousuario, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscardocumentousuario, self).get_context_data(**kwargs)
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
        q = self.request.GET.get('q')
        errors = []
        if not q:
            errors.append('No dejes el campo vacio')
        elif len(q) > 12:
            errors.append('Solo se permiten 12 caracteres')
        else:
            context['busdoc'] = Usuarioas.objects.filter(documento=q)
        return context


@login_required(login_url=URL_LOGIN)
@permission_required('usuarios.add_usuarioas', login_url=URL_LOGIN)
def guardausuexitoso(request):
    return render(request, 'guardadoexitoso.html',)


class NuevoUsuario(CreateView):
    template_name = 'usuarios_form.html'
    model = Usuarioas
    form_class = UsuariosasForm

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_usuarioas'):
            return redirect('/accesonopermitido')
        return super(NuevoUsuario, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(NuevoUsuario, self).get_context_data(**kwargs)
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

    def form_valid(self, form,**kwargs):
        usuario = form.cleaned_data['documento']
        form.instance.username = usuario
        return super(NuevoUsuario, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('usuarios:urlguardadoexitoso')


class EditarUsuario(UpdateView):
    template_name='usuarios_form.html'
    model = Usuarioas
    form_class = UsuariosasForm
    success_url = '/usuarios/guardadoexitoso'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_usuarioas'):
            return redirect('/accesodenegado')
        return super(EditarUsuario, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(EditarUsuario, self).get_context_data(**kwargs)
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



class buscarusufamilia(TemplateView):
    template_name = 'pfamilia.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(buscarusufamilia, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusufamilia, self).get_context_data(**kwargs)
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
        context['docb'] = None
        context['codfa']=self.kwargs.get('codfa')
        return context


class listafamilia(TemplateView):
    template_name = 'listafamilia.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/accesodenegado')
        return super(listafamilia, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listafamilia, self).get_context_data(**kwargs)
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
        doc = self.request.GET.get('q')
        docb = self.kwargs.get('doc')

        if docb == 'None':
            try:
                busdoc = Usuarioas.objects.get(documento=doc)
                context['usuarios']=Usuarioas.objects.get(documento=doc)
                try:
                    context['doc'] = doc
                    context['familia'] = Familia.objects.get(usuario=busdoc.id)
                    familia = Familia.objects.get(usuario=busdoc.id)
                    try:
                        context['codfamilia'] = Codigofamilia.objects.get(codigofamilia=busdoc.id)
                        codfamilia = Familia.objects.get(usuario=busdoc.id)
                        context['listafamilia'] = Familia.objects.filter(codfamilia=codfamilia.codfamilia)
                    except Codigofamilia.DoesNotExist:
                        context['codfamilia'] = None
                        context['listafamilia'] = Familia.objects.filter(codfamilia=familia.codfamilia)
                except Familia.DoesNotExist:
                    context['familia'] = None
                    try:
                        context['codfamilia'] = Codigofamilia.objects.get(codigofamilia=busdoc.id)
                    except Codigofamilia.DoesNotExist:
                        context['codfamilia']= None

                    print('holaa')
            except Usuarioas.DoesNotExist:
                context['usuarios']=None

        else:
            try:
                busdoc = Usuarioas.objects.get(documento=docb)
                context['usuarios'] = Usuarioas.objects.get(documento=docb)
                try:
                    context['doc'] = docb
                    context['familia'] = Familia.objects.get(usuario=busdoc.id)
                    familia = Familia.objects.get(usuario=busdoc.id)
                    try:
                        context['codfamilia'] = Codigofamilia.objects.get(codigofamilia=busdoc.id)
                        codfamilia = Familia.objects.get(usuario=busdoc.id)
                        context['listafamilia'] = Familia.objects.filter(codfamilia=codfamilia.codfamilia)
                    except Codigofamilia.DoesNotExist:
                        context['codfamilia'] = None
                        context['listafamilia'] = Familia.objects.filter(codfamilia=familia.codfamilia)
                except Familia.DoesNotExist:
                    context['familia'] = None
                    try:
                        context['codfamilia'] = Codigofamilia.objects.get(codigofamilia=busdoc.id)
                    except Codigofamilia.DoesNotExist:
                        context['codfamilia']= None
            except Usuarioas.DoesNotExist:
                context['usuarios'] = None
        return context


class Nuevoacodfamilia(SuccessMessageMixin, CreateView):
    template_name = 'codfamilia_form.html'
    model = Codigofamilia
    form_class= CodigofamiliaForm
    success_message = 'Código creado con éxito'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_familia'):
            return redirect('/accesodenegado/')
        return super(Nuevoacodfamilia, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevoacodfamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevoacodfamilia, self).get_context_data(**kwargs)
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
        context['doc'] = self.kwargs.get('doc')
        return context

    def form_valid(self, form,**kwargs):
        doc = self.kwargs.get('doc')
        usu = Usuarioas.objects.get(documento=doc)
        form.instance.codigofamilia = usu.id
        return super(Nuevoacodfamilia, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('usuarios:urllistafamilia', kwargs={'doc': doc})


class Nuevofamilia(SuccessMessageMixin, CreateView):
    template_name = 'familia_form.html'
    model = Familia
    form_class= FamiliaForm
    success_message = 'Código creado con éxito'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_familia'):
            return redirect('/accesodenegado/')
        return super(Nuevofamilia, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevofamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevofamilia, self).get_context_data(**kwargs)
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
        context['doc'] = self.kwargs.get('doc')
        context['codfa'] = self.kwargs.get('codfa')
        codfa= self.kwargs.get('codfa')
        familialist= Familia.objects.filter(codfamilia=codfa)
        padre = False
        madre = False
        jefe = False
        for lis in familialist:
            if lis.parentesco=='1':
                padre = True
            if lis.parentesco=='2':
                madre=True
            if lis.jefehogar==True:
                jefe=True
        context['padre']=padre
        context['madre']=madre
        context['jefe']=jefe
        return context

    def form_valid(self, form,**kwargs):
        doc = self.kwargs.get('doc')
        codfa = self.kwargs.get('codfa')
        usu = Usuarioas.objects.get(documento=doc)
        parentesco = self.request.POST['parentesco']
        form.instance.usuario_id = usu.id
        form.instance.codfamilia_id=codfa
        form.instance.parentesco=parentesco
        return super(Nuevofamilia, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('usuarios:urllistafamilia', kwargs={'doc': doc})


class Editarfamilia(UpdateView):
    template_name = 'familia_form.html'
    model = Familia
    form_class = FamiliaForm
    success_message = 'familia Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.add_familia'):
            return redirect('/accesodenegado/')
        return super(Editarfamilia, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarfamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarfamilia, self).get_context_data(**kwargs)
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
        context['doc'] = self.kwargs.get('doc')
        context['codfa'] = self.kwargs.get('codfa')
        codfa = self.kwargs.get('codfa')
        familialist = Familia.objects.filter(codfamilia=codfa)
        padre = False
        madre = False
        jefe = False
        for lis in familialist:
            if lis.parentesco == '1':
                padre = True
            if lis.parentesco == '2':
                madre = True
            if lis.jefehogar == True:
                jefe = True
        context['padre'] = padre
        context['madre'] = madre
        context['jefe'] = jefe
        return context

    def form_valid(self, form,**kwargs):
        doc = self.kwargs.get('doc')
        codfa = self.kwargs.get('codfa')
        usu = Usuarioas.objects.get(documento=doc)
        parentesco = self.request.POST['parentesco']
        form.instance.parentesco=parentesco
        return super(Editarfamilia, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('usuarios:urllistafamilia',kwargs={'doc': doc})


class Eliminarfamilia(DeleteView):
    template_name='eliminarfamilia.html'
    model = Familia

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.delete_familia'):
            return redirect('/accesodenegado/')
        return super(Eliminarfamilia, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Eliminarfamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Eliminarfamilia, self).get_context_data(**kwargs)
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
        context['doc'] = self.kwargs.get('doc')
        return context

    def get_success_url(self):

        return reverse('usuarios:urlBuscarusuariofamilia')


class buscarfamiliar(TemplateView):
    template_name = 'buscarfamiliar.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/accesodenegado')
        return super(buscarfamiliar, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarfamiliar, self).get_context_data(**kwargs)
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
        context['docb'] = None
        context['codfa'] = self.kwargs.get('codfa')
        return context


class listafamiliar(TemplateView):
    template_name = 'listafamiliar.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/accesodenegado')
        return super(listafamiliar, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listafamiliar, self).get_context_data(**kwargs)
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
        doc= self.request.GET.get('q')
        errors = []
        docb = self.kwargs.get('doc')
        context['codfa']=self.kwargs.get('codfa')
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo se permiten 12 caracteres')
                context['errors'] = errors
            else:
                context['busdoc'] = Usuarioas.objects.filter(documento=doc)
                if  context['busdoc']:
                    usu = Usuarioas.objects.get(documento=doc)
                    context['familia'] = Familia.objects.filter(usuario=usu.id)

        else:
            if not docb:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(docb) > 12:
                errors.append('Solo se permiten 12 caracteres')
                context['errors'] = errors
            else:
                context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                if  context['busdoc']:
                    usu = Usuarioas.objects.get(documento=docb)
        return context


class Reportesusuarios(ListView):
    template_name = 'reportesusuarios.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(Reportesusuarios, self).dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Usuarioas.objects.all()

    def get_context_data(self, **kwargs):
        context = super(Reportesusuarios, self).get_context_data(**kwargs)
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




class Reportefamilia(TemplateView):
    template_name = 'reportesfamiliap.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(Reportefamilia, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Reportefamilia, self).get_context_data(**kwargs)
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

        idaco = self.kwargs.get('idaco')
        ganadero = Ganadero.objects.filter(acopio=idaco)
        idusuarios = []
        listafamillia = []
        listacodfamilia=[]
        for gan  in ganadero:
            idusuarios.append(gan.usuario.id)

        for usu in idusuarios:
            familia = Familia.objects.get(usuario=usu)
            listacodfamilia.append(familia.codfamilia)
        for fam in listacodfamilia:
            fami = Familia.objects.filter(codfamilia=fam)
            listafamillia.append(fami)
        context['familia'] =listafamillia
        return context


class listafamiliapublico(TemplateView):
    template_name = 'listafamiliapublico.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/accesodenegado')
        return super(listafamiliapublico, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listafamiliapublico, self).get_context_data(**kwargs)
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
        iduser = self.request.user.id
        try:
            familia = Familia.objects.get(usuario=iduser)
            context['familia'] = Familia.objects.get(usuario=iduser)
            context['listafamilia']= Familia.objects.filter(codfamilia=familia.codfamilia)
        except Familia.DoesNotExist:
            context['familia']= None
        return context


class Reportefamiliasecre(TemplateView):
    template_name = 'familiasecretaria.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(Reportefamiliasecre, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Reportefamiliasecre, self).get_context_data(**kwargs)
        iduserr= self.request.user.id
        context['rol'] = Group.objects.filter(user=iduserr)
        rol = Group.objects.filter(user=iduserr)
        context['usuario'] = Usuarioas.objects.get(id=iduserr)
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

        iduser = self.request.user.id
        print('holaa1')
        try:
            secrtearia = Secretaria.objects.get(usuario=iduser)
            ganadero = Ganadero.objects.filter(acopio=secrtearia.acopio)

            idusuarios = []
            listafamillia = []
            listacodfamilia = []
            for gan in ganadero:
                idusuarios.append(gan.usuario.id)
            for usu in idusuarios:
                familia = Familia.objects.get(usuario=usu)
                listacodfamilia.append(familia.codfamilia.id)
            for fam in listacodfamilia:
                fami = Familia.objects.filter(codfamilia=fam)
                listafamillia.append(fami)
            context['familia'] = listafamillia

        except Familia.DoesNotExist:
            context['familia']=None

        return context


class Reporteganaderosecre(TemplateView):
    template_name = 'listaganaderoseretaria.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(Reporteganaderosecre, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Reporteganaderosecre, self).get_context_data(**kwargs)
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
        iduser = self.request.user.id
        secrtearia = Secretaria.objects.get(usuario=iduser)
        sqlnc = ("select gan.estado , gan.estadoasociado,ac.nombreacopio , usu.tipodocumento ,usu.documento, "
                 "usu.apellido1,usu.apellido2,usu.nombre1,usu.nombre2,usu.genero,usu.telefono,usu.celular, "
                 "usu.email from ganadero_ganadero gan inner join "
                 "ganadero_ganadero_acopio aco on (aco.ganadero_id=gan.id) inner join "
                 "usuarios_usuarioas usu on (gan.usuario_id=usu.id) inner join "
                 "administracion_acopio ac on (ac.id=aco.acopio_id) where aco.acopio_id=%s")
        cursornc = connection.cursor()
        cursornc.execute(sqlnc, [secrtearia.acopio.id])
        context['familia'] = namedtuplefetchall(cursornc)
        return context


class Reporteganaderopre(TemplateView):
    template_name = 'listaganaderop.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/accesodenegado')
        return super(Reporteganaderopre, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Reporteganaderopre, self).get_context_data(**kwargs)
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
        idaco = self.kwargs.get('idaco')
        sqlnc = ("select gan.estado , gan.estadoasociado,ac.nombreacopio , usu.tipodocumento ,usu.documento, "
                 "usu.apellido1,usu.apellido2,usu.nombre1,usu.nombre2,usu.genero,usu.telefono,usu.celular, "
                 "usu.email from ganadero_ganadero gan inner join "
                 "ganadero_ganadero_acopio aco on (aco.ganadero_id=gan.id) inner join "
                 "usuarios_usuarioas usu on (gan.usuario_id=usu.id) inner join "
                 "administracion_acopio ac on (ac.id=aco.acopio_id) where aco.acopio_id=%s")
        cursornc = connection.cursor()
        cursornc.execute(sqlnc, [idaco])
        context['familia'] = namedtuplefetchall(cursornc)
        return context

