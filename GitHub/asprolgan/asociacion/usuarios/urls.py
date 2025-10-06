from django.conf.urls import url
from .views import ViewIngresoPortal,cerrarsesion,buscarusuario,NuevoUsuario,\
    guardausuexitoso,buscardocumentousuario,EditarUsuario,buscarusufamilia

urlpatterns = [
    url(r'^ingreso/$', ViewIngresoPortal, name="urllogin"),
    url(r'^salida/$', cerrarsesion, name="urlsalir"),
    url(r'^buscarusuario/$', buscarusuario.as_view(), name="urlBuscarusuario"),
    url(r'^nuevosuario/$', NuevoUsuario.as_view(), name="urlnuevousuario"),
    url(r'^guardadoexitoso/$', guardausuexitoso, name="urlguardadoexitoso"),
    url(r'^datosusuario/$', buscardocumentousuario, name="urldatosusuario"),
    url(r'^editarusuario/(?P<pk>.*)/$', EditarUsuario.as_view(), name="urleditarusuario"),
    url(r'^pfamilia/$', buscarusufamilia.as_view(), name="urlBuscarusuariofamilia"),


]