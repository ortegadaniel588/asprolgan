from django.shortcuts import render
from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect, render, reverse
from asociacion.settings import URL_LOGIN
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from django.utils.decorators import method_decorator
from .models import Ganadero,Registroleche,Entregaleche,Pagosleche
from .forms import GanaderoForm,RegistrolecheForm,EditarlecheForm,EntregalecheForm,PagoslecheForm
from usuarios.models import  Usuarioas
from administracion.models import  Acopio,Operador,Tesorera,Asociacion
from easy_pdf.views import PDFTemplateView


# Create your views here.
class pganadero(TemplateView):
    template_name = 'pganadero.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_ganadero'):
            return redirect('/publico/accesodenegado')
        return super(pganadero, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(pganadero, self).get_context_data(**kwargs)
        context['docb'] = None
        return context


class listaganadero(TemplateView):
    template_name = 'listaganadero.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_ganadero'):
            return redirect('/publico/accesodenegado')
        return super(listaganadero, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listaganadero, self).get_context_data(**kwargs)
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
                    context['ganadero'] = Ganadero.objects.filter(usuario=usu.id)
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
                    context['ganadero'] = Ganadero.objects.filter(usuario=usu.id)
                except Usuarioas.DoesNotExist:
                    context['busdoc']= None

        return context


class Nuevoganadero(SuccessMessageMixin, CreateView):
    template_name = 'ganadero_form.html'
    model = Ganadero
    form_class = GanaderoForm
    success_message = 'ganadero creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.add_ganadero'):
            return redirect('/publico/accesodenegado/')
        return super(Nuevoganadero, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevoganadero, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevoganadero, self).get_context_data(**kwargs)
        context['doc'] = self.kwargs.get('doc')
        context['acopios']= Acopio.objects.all()
        return context

    def form_valid(self, form):
        doc = self.kwargs.get('doc')
        usu=Usuarioas.objects.get(documento=doc)
        form.instance.usuario_id = usu.id
        return super(Nuevoganadero, self).form_valid(form)

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('ganadero:urllistaganadero', kwargs={'doc': doc})


class Editarganadero(UpdateView):
    template_name = 'editarganadero.html'
    model = Ganadero
    form_class = GanaderoForm
    success_message = 'Ganadero Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_ganadero'):
            return redirect('/publico/accesodenegado/')
        return super(Editarganadero, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarganadero, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarganadero, self).get_context_data(**kwargs)
        context['doc'] = self.kwargs.get('doc')
        context['acopios'] = Acopio.objects.all()
        return context

    def get_success_url(self):
        doc = self.kwargs.get('doc')
        return reverse('ganadero:urllistaganadero',kwargs={'doc': doc})


#registro de leche
class Listaganaderoleche(TemplateView):
    template_name = 'listregistroleche.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_registroleche'):
            return redirect('/publico/accesodenegado')
        return super(Listaganaderoleche, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Listaganaderoleche, self).get_context_data(**kwargs)
        iduser = self.request.user.id
        try:
            operador = Operador.objects.get(usuario=iduser,estadoactivo=1)
            context['operador'] = Operador.objects.get(usuario=iduser,estadoactivo=1)
            context['listaganaderoleche'] = Ganadero.objects.filter(acopio=operador.acopio,estado=1)
            context['acopio'] = operador.acopio.id
        except Operador.DoesNotExist:
            context['operador']=None
        return context


class noevoregistroleche(SuccessMessageMixin, CreateView):
    template_name = 'registroleche_form.html'
    model = Registroleche
    form_class = RegistrolecheForm
    success_message = 'registro creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.add_registroleche'):
            return redirect('/publico/accesodenegado/')
        return super(noevoregistroleche, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(noevoregistroleche, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(noevoregistroleche, self).get_context_data(**kwargs)
        context['gan'] = self.kwargs.get('gan')
        context['aco'] = self.kwargs.get('aco')
        return context

    def form_valid(self, form):
        gan = self.kwargs.get('gan')
        aco = self.kwargs.get('aco')
        form.instance.ganadero_id = gan
        form.instance.acopio_id = aco
        return super(noevoregistroleche, self).form_valid(form)

    def get_success_url(self):
        return reverse('ganadero:urlpregistroleche')


class Listaprueba(TemplateView):
    template_name = 'listaprueba.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_registroleche'):
            return redirect('/publico/accesodenegado')
        return super(Listaprueba, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Listaprueba, self).get_context_data(**kwargs)
        context['gan'] = self.kwargs.get('gan')
        context['aco'] = self.kwargs.get('aco')
        gan = self.kwargs.get('gan')
        aco = self.kwargs.get('aco')
        inicio = self.request.GET.get('inicio')
        fin = self.request.GET.get('fin')
        try:
            if inicio == None and fin ==None:
                context['registro']=Registroleche.objects.filter(pruebareductasa=1,resulreductasa=None,ganadero=gan,acopio=aco)
            else:
                context['registro']= Registroleche.objects.filter(fechaentrega__range=[inicio, fin],ganadero=gan,acopio=aco)
        except Registroleche.DoesNotExist:
            context['registro']=None
        return context


class Editarprueba(UpdateView):
    template_name = 'editarprueba_form.html'
    model = Registroleche
    form_class = EditarlecheForm
    success_message = 'Ganadero Editada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_ganadero'):
            return redirect('/publico/accesodenegado/')
        return super(Editarprueba, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Editarprueba, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Editarprueba, self).get_context_data(**kwargs)
        context['gan'] = self.kwargs.get('gan')
        context['aco'] = self.kwargs.get('aco')
        return context

    def get_success_url(self):
        gan = self.kwargs.get('gan')
        aco = self.kwargs.get('aco')
        return reverse('ganadero:urllistaprueba',kwargs={'gan': gan,'aco':aco})


#entrega de leche
class listaentregaleche(TemplateView):
    template_name = 'listaentregaleche.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_registroleche'):
            return redirect('/publico/accesodenegado')
        return super(listaentregaleche, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(listaentregaleche, self).get_context_data(**kwargs)
        iduser = self.request.user.id
        inicio = self.request.GET.get('inicio')
        fin = self.request.GET.get('fin')
        try:
            operador = Operador.objects.get(usuario=iduser,estadoactivo=1)
            context['operador'] = Operador.objects.get(usuario=iduser,estadoactivo=1)

            try:
                if inicio == None and fin == None:
                    context['listaganaderoleche'] = Entregaleche.objects.filter(acopio=operador.acopio,operador=operador.id)
                else:
                    context['listaganaderoleche'] = Entregaleche.objects.filter(fechaentrega__range=[inicio, fin],
                                                     acopio=operador.acopio,operador=operador.id)
                    print('ingreso')

            except Entregaleche.DoesNotExist:
                context['listaganaderoleche']=None
            context['acopio'] = operador.acopio.id
            context['operador']= operador.id
        except Operador.DoesNotExist:
            context['operador']=None
        return context


class Nuevaentregaleche(SuccessMessageMixin, CreateView):
    template_name = 'entregaleche_form.html'
    model = Entregaleche
    form_class = EntregalecheForm
    success_message = 'Entrega creada'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.add_entregaleche'):
            return redirect('/publico/accesodenegado/')
        return super(Nuevaentregaleche, self).dispatch(request, *args, **kwargs)

    def _init_(self, **kwargs):
        super(Nuevaentregaleche, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Nuevaentregaleche, self).get_context_data(**kwargs)
        context['operador'] = self.kwargs.get('ope')
        context['acopio'] = self.kwargs.get('aco')
        return context

    def form_valid(self, form):
        ope = self.kwargs.get('ope')
        aco = self.kwargs.get('aco')
        form.instance.operador_id = ope
        form.instance.acopio_id = aco
        return super(Nuevaentregaleche, self).form_valid(form)

    def get_success_url(self):
        return reverse('ganadero:urlentregaleche')


class Listapagoleche(TemplateView):
    template_name = 'listaganaderopago.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_pagosleche'):
            return redirect('/publico/accesodenegado')
        return super(Listapagoleche, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Listapagoleche, self).get_context_data(**kwargs)
        iduser = self.request.user.id

        try:
            operador = Tesorera.objects.get(usuario=iduser,estadoactivo=1)
            context['operador'] = Tesorera.objects.get(usuario=iduser,estadoactivo=1)
            context['listaganaderoleche'] = Ganadero.objects.filter(acopio=operador.acopio,estado=1)
            context['acopio'] = operador.acopio.id
            context['idteso'] = operador.id
        except Tesorera.DoesNotExist:
            context['operador']=None
        return context


class Listapago(TemplateView):
    template_name = 'listapagos.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_pagosleche'):
            return redirect('/publico/accesodenegado')
        return super(Listapago, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Listapago, self).get_context_data(**kwargs)
        idgan = self.kwargs.get('idgan')
        idaco = self.kwargs.get('idaco')
        context['idgan']= self.kwargs.get('idgan')
        context['idaco'] = self.kwargs.get('idaco')
        context['idteso'] = self.kwargs.get('idteso')
        try:
            context['listaleche']= Registroleche.objects.filter(ganadero=idgan, acopio=idaco,pago=0)
        except Registroleche.DoesNotExist:
            context['listaleche']=None

        return context


class Listapagar(CreateView):
    global lista,context

    template_name = 'listapagar.html'
    model = Pagosleche
    form_class = PagoslecheForm

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_pagosleche'):
            return redirect('/publico/accesodenegado')
        return super(Listapagar, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Listapagar, self).get_context_data(**kwargs)
        lista = []
        totallitross = 0
        tamano = self.request.GET.get('tama')
        taman = int(tamano)
        for ta in range(taman + 1):
            id = self.request.GET.get('pagar' + str(ta))
            if id is not None:
                lista.append(int(id))
        for lis in lista:
            registro = Registroleche.objects.get(id=lis)
            totallitross = totallitross + registro.cantidad
        context['totallitros'] = totallitross
        idleche = ','.join(str(v) for v in lista)
        context['lista'] = idleche
        context['listaids'] = len(lista)
        return context

    def form_valid(self, form, **kwargs):
        acopio = self.kwargs.get('idaco')
        ganadero = self.kwargs.get('idgan')
        tesorero = self.kwargs.get('idteso')
        valorlitro=form.cleaned_data['valorlitro']
        descuento=form.cleaned_data['descuento']
        totallitros= self.request.POST['totallitros']
        idleche = self.request.POST['lista']
        totall=float(totallitros) * float(valorlitro)
        form.instance.tesorera_id = tesorero
        form.instance.ganadero_id = ganadero
        form.instance.acopio_id = acopio
        form.instance.totallitros = totallitros
        form.instance.pagototal = totall
        form.instance.idregistroleche = idleche
        form.instance.total = totall-descuento
        listaid = idleche.split(',')
        for  lis in listaid:
            Registroleche.objects.filter(id=lis).update(pago=1)
        return super(Listapagar, self).form_valid(form)

    def get_success_url(self):
        return reverse('ganadero:urlpagoexitoso')


class Pagoexitoso(TemplateView):
    template_name = 'guardadoexitosopago.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_pagosleche'):
            return redirect('/publico/accesodenegado')
        return super(Pagoexitoso, self).dispatch(request, *args, **kwargs)


class historialpagos(TemplateView):
    template_name = 'historialpagos.html'

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('ganadero.change_pagosleche'):
            return redirect('/publico/accesodenegado')
        return super(historialpagos, self).dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(historialpagos, self).get_context_data(**kwargs)
        idgan = self.kwargs.get('idgan')
        idaco = self.kwargs.get('idaco')
        teso = self.kwargs.get('idteso')
        context['idgan']= self.kwargs.get('idgan')
        context['idaco'] = self.kwargs.get('idaco')
        context['idteso'] = self.kwargs.get('idteso')

        try:
            context['historial']= Pagosleche.objects.filter(ganadero=idgan, acopio=idaco,tesorera=teso)
        except Pagosleche.DoesNotExist:
            context['historial']=None

        return context

class Imprimirpago(PDFTemplateView):
    template_name = 'imprimirpago.html'
    global listat

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('sisevalseg.change_seguimientoestudiante'):
            return redirect('/home/accesonopermitido')
        return super(Imprimirpago, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(Imprimirpago, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(Imprimirpago, self).get_context_data(**kwargs)
        listat = []
        idgan = self.kwargs.get('idgan')
        idaco = self.kwargs.get('idaco')
        idteso = self.kwargs.get('idteso')
        idpago = self.kwargs.get('idpago')
        context['acopio'] = Acopio.objects.get(id=idaco)
        idleche =  Pagosleche.objects.get(id=idpago)
        idlistleche=idleche.idregistroleche
        context['valorlitro']=idleche.valorlitro
        context['totallitros']=idleche.totallitros
        context['pagototal']=idleche.pagototal
        context['descuento']=idleche.descuento
        context['descripcion']=idleche.descripcion
        context['fecha']=idleche.fechapago
        context['total']=idleche.total
        context['ganadero'] = Ganadero.objects.get(id=idgan)
        context['tesorero'] = Tesorera.objects.get(id=idteso)
        lista=idlistleche.split(',')
        for idlis in lista:
            idleche = Registroleche.objects.get(id=idlis)
            listat.append(idleche)


        context['lista'] = listat

        return context

class listapagostotal(TemplateView):
    template_name = 'listapagostotal.html'
    global listat

    @method_decorator(login_required(login_url=URL_LOGIN))
    def dispatch(self, request, *args, **kwargs):
        if not request.user.has_perm('sisevalseg.change_seguimientoestudiante'):
            return redirect('/home/accesonopermitido')
        return super(listapagostotal, self).dispatch(request, *args, **kwargs)

    def __init__(self, **kwargs):
        super(listapagostotal, self).__init__(**kwargs)
        self.kwargs = None

    def get_context_data(self, **kwargs):
        context = super(listapagostotal, self).get_context_data(**kwargs)
        iduser = self.request.user.id
        inicio = self.request.GET.get('inicio')
        fin = self.request.GET.get('fin')

        try:
            operador = Tesorera.objects.get(usuario=iduser, estadoactivo=1)
            context['operador'] = Tesorera.objects.get(usuario=iduser, estadoactivo=1)
            if inicio == None and fin == None:
                context['listaganaderoleche'] = Pagosleche.objects.filter(acopio=operador.acopio, tesorera=operador.id)
            else:
                context['listaganaderoleche'] = Pagosleche.objects.filter(fechapago__range=[inicio, fin],
                                                                          acopio=operador.acopio, tesorera=operador.id)

            context['acopio'] = operador.acopio.id
            context['idteso'] = operador.id

        except Tesorera.DoesNotExist:
            context['operador'] = None
        return context
