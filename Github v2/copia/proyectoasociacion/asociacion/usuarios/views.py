from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render, reverse
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from django.utils.decorators import method_decorator
from .forms import UsuariosasForm
from django.contrib.messages.views import SuccessMessageMixin
from .forms import Ingresousuario,CodigofamiliaForm,FamiliaForm
from .models import Usuarioas,Codigofamilia,Familia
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

    def get_context_data(self, **kwargs):
        context = super(buscarusufamilia, self).get_context_data(**kwargs)
        context['docb'] = None
        context['codfa']=self.kwargs.get('codfa')
        return context


class listafamilia(TemplateView):
    template_name = 'listafamilia.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/publico/accesodenegado')
        return super(listafamilia, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listafamilia, self).get_context_data(**kwargs)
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
    success_message = 'Codigo creado'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.add_asociacion'):
            return redirect('/publico/accesodenegado/')
        return super(Nuevoacodfamilia, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevoacodfamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevoacodfamilia, self).get_context_data(**kwargs)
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
    success_message = 'Codigo creado'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('Usuarios.add_Familia'):
            return redirect('/publico/accesodenegado/')
        return super(Nuevofamilia, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevofamilia, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevofamilia, self).get_context_data(**kwargs)
        context['doc'] = self.kwargs.get('doc')
        context['codfa'] = self.kwargs.get('codfa')
        return context

    def form_valid(self, form,**kwargs):
        doc = self.kwargs.get('doc')
        codfa = self.kwargs.get('codfa')
        usu = Usuarioas.objects.get(documento=doc)
        form.instance.usuario_id = usu.id
        form.instance.codfamilia_id=codfa
        return super(Nuevofamilia, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('usuarios:urllistafamilia', kwargs={'doc': doc})


class buscarfamiliar(TemplateView):
    template_name = 'buscarfamiliar.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_familia'):
            return redirect('/publico/accesodenegado')
        return super(buscarfamiliar, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(buscarfamiliar, self).get_context_data(**kwargs)
        context['docb'] = None
        context['codfa'] = self.kwargs.get('codfa')
        return context


class listafamiliar(TemplateView):
    template_name = 'listafamiliar.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('administracion.change_familiar'):
            return redirect('/publico/accesodenegado')
        return super(listafamiliar, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listafamiliar, self).get_context_data(**kwargs)
        doc= self.request.GET.get('q')
        errors = []
        docb = self.kwargs.get('doc')
        context['codfa']=self.kwargs.get('codfa')
        if docb =='None':
            if not doc:
                errors.append('No dejes el campo vacio')
                context['errors'] = errors
            elif len(doc) > 12:
                errors.append('Solo son permitos 12 caracteres')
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
                errors.append('Solo son permitos 12 caracteres')
                context['errors'] = errors
            else:
                context['busdoc'] = Usuarioas.objects.filter(documento=docb)
                if  context['busdoc']:
                    usu = Usuarioas.objects.get(documento=docb)
        return context


class Reportesusuarios(TemplateView):
    template_name = 'reportesusuarios.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('usuarios.change_usuarioas'):
            return redirect('/publico/accesodenegado')
        return super(Reportesusuarios, self).dispatch(request, *args, **kwargs)

