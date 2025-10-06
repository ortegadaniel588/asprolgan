from django.conf.urls import url
from .views import ViewIngresoPortal,cerrarsesion,buscarusuario,NuevoUsuario,\
    guardausuexitoso,buscardocumentousuario,EditarUsuario,buscarusufamilia,\
    listafamilia,Nuevoacodfamilia,Nuevofamilia,buscarfamiliar,listafamiliar,\
    Reportesusuarios

urlpatterns = [
    url(r'^ingreso/$', ViewIngresoPortal, name="urllogin"),
    url(r'^salida/$', cerrarsesion, name="urlsalir"),
    url(r'^buscarusuario/$', buscarusuario.as_view(), name="urlBuscarusuario"),
    url(r'^nuevosuario/$', NuevoUsuario.as_view(), name="urlnuevousuario"),
    url(r'^guardadoexitoso/$', guardausuexitoso, name="urlguardadoexitoso"),
    url(r'^datosusuario/$', buscardocumentousuario, name="urldatosusuario"),
    url(r'^editarusuario/(?P<pk>.*)/$', EditarUsuario.as_view(), name="urleditarusuario"),
    #familia
    url(r'^pfamilia/$', buscarusufamilia.as_view(), name="urlBuscarusuariofamilia"),
    url(r'^listafamilia/(?P<doc>.*)/$', listafamilia.as_view(), name="urllistafamilia"),
    url(r'^nuevocodfamilia/(?P<doc>.*)/$', Nuevoacodfamilia.as_view(), name="urlnuevocodfamilia"),
    url(r'^nuevofamilia/(?P<doc>.*)/(?P<codfa>.*)/$', Nuevofamilia.as_view(), name="urlnuevofamilia"),
    url(r'^buscarfamiliar/(?P<codfa>.*)$', buscarfamiliar.as_view(), name="urlbuscarfamiliar"),
    url(r'^listafamiliar/(?P<doc>.*)/(?P<codfa>.*)$', listafamiliar.as_view(), name="urllistafamiliar"),
    #reportes
    url(r'^reporteusuarios/$', Reportesusuarios.as_view(), name="urlreporteusuarios"),


]