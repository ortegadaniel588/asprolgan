from django.conf.urls import url
from .views import ViewIngresoPortal,cerrarsesion,buscarusuario,NuevoUsuario,\
    guardausuexitoso,buscardocumentousuario,EditarUsuario,buscarusufamilia,\
    listafamilia,Nuevoacodfamilia,Nuevofamilia,buscarfamiliar,listafamiliar,\
    Reportesusuarios,Reportefamilia,Editarfamilia,Eliminarfamilia,listafamiliapublico,\
    Reportefamiliasecre,Reporteganaderosecre,Reporteganaderopre

urlpatterns = [
    url(r'^ingreso/$', ViewIngresoPortal, name="urllogin"),
    url(r'^salida/$', cerrarsesion, name="urlsalir"),
    url(r'^buscarusuario/$', buscarusuario.as_view(), name="urlBuscarusuario"),
    url(r'^nuevosuario/$', NuevoUsuario.as_view(), name="urlnuevousuario"),
    url(r'^guardadoexitoso/$', guardausuexitoso, name="urlguardadoexitoso"),
    url(r'^datosusuario/$', buscardocumentousuario.as_view(), name="urldatosusuario"),
    url(r'^editarusuario/(?P<pk>.*)/$', EditarUsuario.as_view(), name="urleditarusuario"),
    #familia
    url(r'^pfamilia/$', buscarusufamilia.as_view(), name="urlBuscarusuariofamilia"),
    url(r'^listafamilia/(?P<doc>.*)/$', listafamilia.as_view(), name="urllistafamilia"),
    url(r'^nuevocodfamilia/(?P<doc>.*)/$', Nuevoacodfamilia.as_view(), name="urlnuevocodfamilia"),
    url(r'^nuevofamilia/(?P<doc>.*)/(?P<codfa>.*)/$', Nuevofamilia.as_view(), name="urlnuevofamilia"),
    url(r'^buscarfamiliar/(?P<codfa>.*)$', buscarfamiliar.as_view(), name="urlbuscarfamiliar"),
    url(r'^listafamiliar/(?P<doc>.*)/(?P<codfa>.*)$', listafamiliar.as_view(), name="urllistafamiliar"),
    url(r'^editarfamilia/(?P<doc>.*)/(?P<codfa>.*)/(?P<pk>.*)/$', Editarfamilia.as_view(), name="urleditarfamilia"),
    url(r'^eliminarfamilia/(?P<doc>.*)/(?P<pk>.*)/$', Eliminarfamilia.as_view(), name="urlelininarfamilia"),
    #reportes
    url(r'^reporteusuarios/$', Reportesusuarios.as_view(), name="urlreporteusuarios"),
    url(r'^reportesfamiliarp/(?P<idaco>.*)/$', Reportefamilia.as_view(), name="urlreportesfamiliap"),
    url(r'^reportesfamiliasecre/$', Reportefamiliasecre.as_view(), name="urlreportesfamiliasecre"),
    url(r'^reportesganaderosecre/$', Reporteganaderosecre.as_view(), name="urlreportesganaderoasecre"),
    url(r'^reportesganaderopre/(?P<idaco>.*)/$', Reporteganaderopre.as_view(), name="urlreportesganaderopre"),

  #publico familia
    url(r'^listafamiliapublico/$', listafamiliapublico.as_view(), name="urllistafamiliapubli"),

]