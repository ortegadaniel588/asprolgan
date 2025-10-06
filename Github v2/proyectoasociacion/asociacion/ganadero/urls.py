from django.conf.urls import url
from .views import pganadero, listaganadero, Nuevoganadero, Editarganadero, Listaganaderoleche, noevoregistroleche, \
    Listaprueba,Editarprueba,listaentregaleche,listaentregalechepresidente,Nuevaentregaleche,Listapagoleche,Listapago,Listapagar,Pagoexitoso,\
    historialpagos,Imprimirpago,listapagostotal,Listalecheregistrada,Nopago,listaganaderoruv,Nuevoruv,Listaganruv,\
    Listalecheregistradap,listapagostotalp,Listalechepublico,listaacopiopublico,principalganaderopublico,Pagoslechepublico,\
    Listaganruvpublico,Nuevoruvpub,aprobarruv,Editarruv

urlpatterns = [

    # ganadero
    url(r'^pganadero/$', pganadero.as_view(), name="urlpganadero"),
    url(r'^listaganadero/(?P<doc>.*)/$', listaganadero.as_view(), name="urllistaganadero"),
    url(r'^nuevoganadero/(?P<doc>.*)/$', Nuevoganadero.as_view(), name="urlnuevoganadero"),
    url(r'^editarganadero/(?P<doc>.*)/(?P<pk>.*)/$', Editarganadero.as_view(), name="urleditarganadero"),
    url(r'^listaganaderoruv/$', listaganaderoruv.as_view(), name="urllistaganaderoruv"),
    url(r'^nuevoruv/(?P<idgan>.*)/(?P<idaco>.*)$', Nuevoruv.as_view(), name="urlnuevoruv"),
    url(r'^listaganruv/(?P<idgan>.*)/(?P<idaco>.*)/$', Listaganruv.as_view(), name="urllistaganruv"),
    url(r'^aprovarruv/$', aprobarruv.as_view(), name="urlaprovarruv"),
    url(r'^editarruvv/(?P<pk>.*)/$', Editarruv.as_view(), name="urleditarruv"),

    # registro de leche
    url(r'^Pregistroleche/$', Listaganaderoleche.as_view(), name="urlpregistroleche"),
    url(r'^nuevoregistro/(?P<gan>.*)/(?P<aco>.*)$', noevoregistroleche.as_view(), name="urlnuevoregistroleche"),
    url(r'^listaprueba/(?P<gan>.*)/(?P<aco>.*)$', Listaprueba.as_view(), name="urllistaprueba"),
    url(r'^editarpruebaleche/(?P<gan>.*)/(?P<aco>.*)/(?P<pk>.*)/$', Editarprueba.as_view(), name="urleditarprueba"),
    #modificado por daniel para el presidente
    url(r'^listaleche/$', Listalecheregistrada.as_view(), name="urllistalecheregistrada"),
    url(r'^listalechep/(?P<idaco>.*)/$', Listalecheregistradap.as_view(), name="urllistalecheregistradap"),
    #entrega de leche
    url(r'^entregaleche/$', listaentregaleche.as_view(), name="urlentregaleche"),
    url(r'^nuevaentregaleche/(?P<ope>.*)/(?P<aco>.*)$', Nuevaentregaleche.as_view(), name="urlnuevaentregaleche"),
    url(r'^listapagoleche/$', Listapagoleche.as_view(), name="urllistapagoleche"),
    url(r'^entregalechep/(?P<idaco>.*)/$', listaentregalechepresidente.as_view(), name="urlentregalechep"),
    #listapagos
    url(r'^listapagousuario/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)$', Listapago.as_view(), name="urllistapagousuario"),
    url(r'^vistapagar/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/$', Listapagar.as_view(), name="urlvistapagar"),
    url(r'^pagoexitoso/$', Pagoexitoso.as_view(), name="urlpagoexitoso"),
    url(r'^historialpagos/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/$', historialpagos.as_view(), name="urlhistorialpagos"),
    url(r'^imprimirpagos/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/(?P<idpago>.*)', Imprimirpago.as_view(),
        name="urlimprimirpago"),
    url(r'^listapagostotal/$', listapagostotal.as_view(), name="urllistapagostotal"),
    url(r'^listapagostotalp/(?P<idaco>.*)/$', listapagostotalp.as_view(), name="urllistapagostotalp"),
    url(r'^nopago/$', Nopago.as_view(), name="urlnopago"),

    #GANADERO PUBLICO REGISTRO DE LECHE PAGOS FAMILIA

    url(r'^acopioganadero/$', listaacopiopublico.as_view(), name="urllistaacopiopublico"),
    url(r'^principalganaderop/(?P<idaco>.*)$', principalganaderopublico.as_view(), name="urlprincipalpublico"),
    url(r'^listalechepublico/(?P<idaco>.*)/$', Listalechepublico.as_view(), name="urllistalechepueblico"),
    url(r'^pagosganaderopp/(?P<idaco>.*)/$', Pagoslechepublico.as_view(), name="urlpagosganaderop"),
    url(r'^listaganruvpublico/(?P<idaco>.*)/$', Listaganruvpublico.as_view(), name="urllistaganruvpublico"),
    url(r'^nuevoruvpub/(?P<idgan>.*)/(?P<idaco>.*)$', Nuevoruvpub.as_view(), name="urlnuevoruvpob"),




]
