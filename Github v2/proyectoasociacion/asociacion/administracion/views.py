from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect, render, reverse
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from django.utils.decorators import method_decorator
from .models import Asociacion, Presidente,Suplente_operador,Vereda,Acopio,Tesorera,Secretaria,Operador
from .forms import AsociacionForm,PresidenteForm,AcopioForm,SecretariaForm,TesoreraForm,OperadorForm
from usuarios.models import  Usuarioas
from django.contrib.auth.models import Group,PermissionsMixin


# asosciacion

class listaasosciacion(TemplateView):
    template_name = 'listaasociacion.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_asociacion'):
            return redirect('/accesodenegado')
        return super(listaasosciacion, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listaasosciacion, self).get_context_data(**kwargs)
        context['asosciacion'] = Asociacion.objects.all()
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


class Nuevaasociacion(SuccessMessageMixin, CreateView):
    template_name = 'asociacion_form.html'
    model = Asociacion
    form_class = AsociacionForm
    success_message = 'Asociacion creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_asociacion'):
            return redirect('/accesodenegado/')
        return super(Nuevaasociacion, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevaasociacion, self)._init_(**kwargs)
        self.kwargs = None

    def form_valid(self, form,**kwargs):
        return super(Nuevaasociacion, self).form_valid(form)

    def get_success_url(self):
        return reverse('administracion:urllistaasociacion')



class Editarasociacion(UpdateView):
    template_name = 'asociacion_form.html'
    model = Asociacion
    form_class = AsociacionForm
    success_message = 'Asociacion Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_asociacion'):
            return redirect('/accesodenegado/')
        return super(Editarasociacion, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarasociacion, self).__init__(**kwargs)
        self.kwargs = None

    def get_success_url(self):
        return reverse('administracion:urllistaasociacion')


#presidente

class Ppresidente(TemplateView):
    template_name = 'ppresidente.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_presidente'):
            return redirect('/accesodenegado')
        return super(Ppresidente, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Ppresidente, self).get_context_data(**kwargs)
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


class buscarusuarios(TemplateView):
    template_name = 'Buscarusuario.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_presidente'):
            return redirect('/accesodenegado')
        return super(buscarusuarios, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusuarios, self).get_context_data(**kwargs)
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
        return context


class listapresidente(TemplateView):
    template_name = 'listpresidente.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_presidente'):
            return redirect('/accesodenegado')
        return super(listapresidente, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listapresidente, self).get_context_data(**kwargs)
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
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                context['busdoc'] = Usuarioas.objects.filter(documento=doc)
                try:
                    usu = Usuarioas.objects.get(documento=doc)
                    context['presidente'] = Presidente.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['presidente']=None

        else:
            if not docb:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(docb) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                    usu = Usuarioas.objects.get(documento=docb)
                    context['presidente'] = Presidente.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['presidente'] = None

        return context


class Nuevopresidente(SuccessMessageMixin, CreateView):
    template_name = 'presidente_form.html'
    model = Presidente
    form_class = PresidenteForm
    success_message = 'Presidente creado'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_presidente'):
            return redirect('/accesodenegado/')
        return super(Nuevopresidente, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevopresidente, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevopresidente, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        return context

    def form_valid(self, form):
        doc = self.kwargs.get('slug')
        presidente = Presidente.objects.all()
        contador = 0
        for list in presidente:
             if list.estadoactivo:
                 contador=1
        if contador == 0:
            usu = Usuarioas.objects.get(documento=doc)
            form.instance.usuario_id = usu.id
        else :
            return redirect('administracion:urlnoguardadopre')
        return super(Nuevopresidente, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistapresidente', kwargs={'doc': doc})


class Noguardadopre(TemplateView):
    template_name = 'noguardopre.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_presidente'):
            return redirect('/accesodenegado')
        return super(Noguardadopre, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Noguardadopre, self).get_context_data(**kwargs)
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


class Editarpresidente(UpdateView):
    template_name = 'presidente_form.html'
    model = Presidente
    form_class = PresidenteForm
    success_message = 'Presidente Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_Presidente'):
            return redirect('/accesodenegado/')
        return super(Editarpresidente, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarpresidente, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarpresidente, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        print(self.kwargs.get('slug'))
        return context

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistapresidente',kwargs={'doc': doc})

#acopio


class listaacopio(TemplateView):
    template_name = 'listaacopio.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_asociacion'):
            return redirect('/accesodenegado')
        return super(listaacopio, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listaacopio, self).get_context_data(**kwargs)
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
        context['acopio'] = Acopio.objects.all()
        return context


class Nuevoacopio(SuccessMessageMixin, CreateView):
    template_name = 'acopio_form.html'
    model = Acopio
    form_class =AcopioForm
    success_message = 'Acopio creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_asociacion'):
            return redirect('/accesodenegado/')
        return super(Nuevoacopio, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevoacopio, self).__init__(**kwargs)
        self.kwargs = None

    def form_valid(self, form,**kwargs):
        return super(Nuevoacopio, self).form_valid(form)

    def get_success_url(self):
        return reverse('administracion:urllistaacopio')


class Editaracopio(UpdateView):
    template_name = 'acopio_form.html'
    model = Acopio
    form_class = AcopioForm
    success_message = 'acopio Editado'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_asociacion'):
            return redirect('/accesodenegado/')
        return super(Editaracopio, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editaracopio, self).__init__(**kwargs)
        self.kwargs = None

    def get_success_url(self):
        return reverse('administracion:urllistaacopio')

#secretaria

class Psecretaria(TemplateView):
    template_name = 'prinsecretaria.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_secretaria'):
            return redirect('/accesodenegado')
        return super(Psecretaria, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Psecretaria, self).get_context_data(**kwargs)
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


class buscarusuariossecre(TemplateView):
    template_name = 'buscarusuariosecre.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_secretaria'):
            return redirect('/accesodenegado')
        return super(buscarusuariossecre, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusuariossecre, self).get_context_data(**kwargs)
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
        return context


class listasecretaria(TemplateView):
    template_name = 'listsecretaria.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_secretaria'):
            return redirect('/accesodenegado')
        return super(listasecretaria, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listasecretaria, self).get_context_data(**kwargs)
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
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=doc)
                    usu = Usuarioas.objects.get(documento=doc)
                    context['secretaria'] = Secretaria.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']= None
        else:
            if not docb:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(docb) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                    usu = Usuarioas.objects.get(documento=docb)
                    context['secretaria'] = Secretaria.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['secretaria']=None
        return context


class Nuevosecretaria(SuccessMessageMixin, CreateView):
    template_name = 'secretaria_form.html'
    model = Secretaria
    form_class = SecretariaForm
    success_message = 'secretaria creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_secretaria'):
            return redirect('/accesodenegado/')
        return super(Nuevosecretaria, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevosecretaria, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevosecretaria, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        return context

    def form_valid(self, form):
        doc = self.kwargs.get('slug')
        usu=Usuarioas.objects.get(documento=doc)
        form.instance.usuario_id = usu.id
        return super(Nuevosecretaria, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistasecretaria', kwargs={'doc': doc})



class Editarsecretaria(UpdateView):
    template_name = 'secretaria_form.html'
    model = Secretaria
    form_class = SecretariaForm
    success_message = 'secrataria Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_secretaria'):
            return redirect('/accesodenegado/')
        return super(Editarsecretaria, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarsecretaria, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarsecretaria, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        print(self.kwargs.get('slug'))
        return context

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistasecretaria',kwargs={'doc': doc})


#tesorera


class Ptesorera(TemplateView):
    template_name = 'ptesorera.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_tesorera'):
            return redirect('/accesodenegado')
        return super(Ptesorera, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Ptesorera, self).get_context_data(**kwargs)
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

class buscarusuariosteso(TemplateView):
    template_name = 'buscartesorera.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_secretaria'):
            return redirect('/accesodenegado')
        return super(buscarusuariosteso, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusuariosteso, self).get_context_data(**kwargs)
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
        return context


class listatesorero(TemplateView):
    template_name = 'listtesorero.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_tesorera'):
            return redirect('/accesodenegado')
        return super(listatesorero, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listatesorero, self).get_context_data(**kwargs)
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
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=doc)
                    usu = Usuarioas.objects.get(documento=doc)
                    context['tesorero'] = Tesorera.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']= None

        else:
            if not docb:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(docb) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                    usu = Usuarioas.objects.get(documento=docb)
                    context['tesorero'] = Tesorera.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']=None
        return context


class Nuevotesorero(SuccessMessageMixin, CreateView):
    template_name = 'tesorero_form.html'
    model = Tesorera
    form_class = TesoreraForm
    success_message = 'Tesorero creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_tesorera'):
            return redirect('/accesodenegado/')
        return super(Nuevotesorero, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevotesorero, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevotesorero, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        return context

    def form_valid(self, form):
        doc = self.kwargs.get('slug')
        usu=Usuarioas.objects.get(documento=doc)
        form.instance.usuario_id = usu.id
        return super(Nuevotesorero, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistatesorero', kwargs={'doc': doc})


class Editartesorero(UpdateView):
    template_name = 'tesorero_form.html'
    model = Tesorera
    form_class = TesoreraForm
    success_message = 'Tesorero Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_tesorera'):
            return redirect('/accesodenegado/')
        return super(Editartesorero, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editartesorero, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editartesorero, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        print(self.kwargs.get('slug'))
        return context

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistatesorero',kwargs={'doc': doc})

#operador
class Poperador(TemplateView):
    template_name = 'poperador.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_operador'):
            return redirect('/accesodenegado')
        return super(Poperador, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Poperador, self).get_context_data(**kwargs)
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


class buscarusuariosop(TemplateView):
    template_name = 'buscaroperador.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_operador'):
            return redirect('/accesodenegado')
        return super(buscarusuariosop, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarusuariosop, self).get_context_data(**kwargs)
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
        return context


class listaoperador(TemplateView):
    template_name = 'listoperador.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_operador'):
            return redirect('/accesodenegado')
        return super(listaoperador, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listaoperador, self).get_context_data(**kwargs)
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
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=doc)
                    usu = Usuarioas.objects.get(documento=doc)
                    context['operador'] = Operador.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']=None

        else:
            if not docb:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(docb) > 12:
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                try:
                    context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                    usu = Usuarioas.objects.get(documento=docb)
                    context['operador'] = Operador.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']=None
        return context


class Nuevooperador(SuccessMessageMixin, CreateView):
    template_name = 'operador_form.html'
    model = Operador
    form_class = OperadorForm
    success_message = 'Operador creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_operador'):
            return redirect('/accesodenegado/')
        return super(Nuevooperador, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevooperador, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevooperador, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        return context

    def form_valid(self, form):
        doc = self.kwargs.get('slug')
        usu=Usuarioas.objects.get(documento=doc)
        form.instance.usuario_id = usu.id
        return super(Nuevooperador, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistaoperador', kwargs={'doc': doc})



class Editarperador(UpdateView):
    template_name = 'operador_form.html'
    model = Operador
    form_class = OperadorForm
    success_message = 'Operador Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_operador'):
            return redirect('/accesodenegado/')
        return super(Editarperador, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarperador, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarperador, self).get_context_data(**kwargs)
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
        context['slug'] = self.kwargs.get('slug')
        print(self.kwargs.get('slug'))
        return context

    def get_success_url(self):
        doc = self.kwargs.get('slug')
        return reverse('administracion:urllistaoperador',kwargs={'doc': doc})


class Informaionacopio(TemplateView):
    template_name = 'informacionacopio.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_presidente'):
            return redirect('/accesodenegado')
        return super(Informaionacopio, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Informaionacopio, self).get_context_data(**kwargs)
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
        context['idaco'] = self.kwargs.get('idaco')
        return context
