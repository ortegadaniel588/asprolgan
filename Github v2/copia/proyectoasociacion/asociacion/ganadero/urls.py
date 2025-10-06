from django.conf.urls import url
from .views import pganadero, listaganadero, Nuevoganadero, Editarganadero, Listaganaderoleche, noevoregistroleche, \
    Listaprueba,Editarprueba,listaentregaleche,Nuevaentregaleche,Listapagoleche,Listapago,Listapagar,Pagoexitoso,\
    historialpagos,Imprimirpago,listapagostotal

urlpatterns = [

    # ganadero
    url(r'^pganadero/$', pganadero.as_view(), name="urlpganadero"),
    url(r'^listaganadero/(?P<doc>.*)/$', listaganadero.as_view(), name="urllistaganadero"),
    url(r'^nuevoganadero/(?P<doc>.*)/$', Nuevoganadero.as_view(), name="urlnuevoganadero"),
    url(r'^editarganadero/(?P<doc>.*)/(?P<pk>.*)/$', Editarganadero.as_view(), name="urleditarganadero"),
    # registro de leche
    url(r'^Pregistroleche/$', Listaganaderoleche.as_view(), name="urlpregistroleche"),
    url(r'^nuevoregistro/(?P<gan>.*)/(?P<aco>.*)$', noevoregistroleche.as_view(), name="urlnuevoregistroleche"),
    url(r'^listaprueba/(?P<gan>.*)/(?P<aco>.*)$', Listaprueba.as_view(), name="urllistaprueba"),
    url(r'^editarpruebaleche/(?P<gan>.*)/(?P<aco>.*)/(?P<pk>.*)/$', Editarprueba.as_view(), name="urleditarprueba"),
    #entrega de leche
    url(r'^entregaleche/$', listaentregaleche.as_view(), name="urlentregaleche"),
    url(r'^nuevaentregaleche/(?P<ope>.*)/(?P<aco>.*)$', Nuevaentregaleche.as_view(), name="urlnuevaentregaleche"),
    url(r'^listapagoleche/$', Listapagoleche.as_view(), name="urllistapagoleche"),
    #listapagos
    url(r'^listapagousuario/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)$', Listapago.as_view(), name="urllistapagousuario"),
    url(r'^vistapagar/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/$', Listapagar.as_view(), name="urlvistapagar"),
    url(r'^pagoexitoso/$', Pagoexitoso.as_view(), name="urlpagoexitoso"),
    url(r'^historialpagos/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/$', historialpagos.as_view(), name="urlhistorialpagos"),
    url(r'^imprimirpagos/(?P<idgan>.*)/(?P<idaco>.*)/(?P<idteso>.*)/(?P<idpago>.*)', Imprimirpago.as_view(),
        name="urlimprimirpago"),
    url(r'^listapagostotal/$', listapagostotal.as_view(), name="urllistapagostotal"),

]
