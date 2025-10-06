from django.conf.urls import url
from .views import listaasosciacion,Nuevaasociacion,Editarasociacion,listapresidente,Nuevopresidente,\
    Editarpresidente,Ppresidente,buscarusuarios,listaacopio,Nuevoacopio,Editaracopio,Psecretaria,\
    buscarusuariossecre,listasecretaria,Nuevosecretaria,Editarsecretaria,Ptesorera,buscarusuariosteso,\
    listatesorero,Nuevotesorero,Editartesorero,Poperador,buscarusuariosop,listaoperador,Nuevooperador,\
    Editarperador,Informaionacopio,Noguardadopre

urlpatterns = [
    #asoaciacion
    url(r'^listaasociacion/$', listaasosciacion.as_view(), name="urllistaasociacion"),
    url(r'^nuevaasociacion/$', Nuevaasociacion.as_view(), name="urlnuevaasociacion"),
    url(r'^editarasociacion/(?P<pk>.*)/$', Editarasociacion.as_view(), name="urleditarasociacion"),

    #presidente
    url(r'^ppresidente/$', Ppresidente.as_view(), name="urlppresidente"),
    url(r'^buscarusuario/$', buscarusuarios.as_view(), name="urlbuscarusuriop"),
    url(r'^listapresidente/(?P<doc>.*)/$', listapresidente.as_view(), name="urllistapresidente"),
    url(r'^nuevopresidente/(?P<slug>.*)/$', Nuevopresidente.as_view(), name="urlnuevopresidente"),
    url(r'^editarpresidente/(?P<slug>.*)/(?P<pk>.*)/$', Editarpresidente.as_view(), name="urleditarpresidente"),
    url(r'^noguardadopre/$', Noguardadopre.as_view(), name="urlnoguardadopre"),

    #acopio
    url(r'^listaacopio/$', listaacopio.as_view(), name="urllistaacopio"),
    url(r'^nuevoacopio/$', Nuevoacopio.as_view(), name="urlnuevoacopio"),
    url(r'^editaracopio/(?P<pk>.*)/$', Editaracopio.as_view(), name="urleditaracopio"),

    #secretaria
    url(r'^psecretaria/$', Psecretaria.as_view(), name="urlpsecretaria"),
    url(r'^buscarsecretaria/$', buscarusuariossecre.as_view(), name="urlbuscarusuriosecre"),
    url(r'^listasecretaria/(?P<doc>.*)/$', listasecretaria.as_view(), name="urllistasecretaria"),
    url(r'^nuevasecretaria/(?P<slug>.*)/$', Nuevosecretaria.as_view(), name="urlnuevosecretaria"),
    url(r'^editarsecretaria/(?P<slug>.*)/(?P<pk>.*)/$', Editarsecretaria.as_view(), name="urleditarsecretaria"),

    #tesorera

    url(r'^ptesorera/$', Ptesorera.as_view(), name="urlptesorera"),
    url(r'^buscartesorero/$', buscarusuariosteso.as_view(), name="urlbuscarusurioteso"),
    url(r'^listatesorero/(?P<doc>.*)/$', listatesorero.as_view(), name="urllistatesorero"),
    url(r'^nuevotesorero/(?P<slug>.*)/$', Nuevotesorero.as_view(), name="urlnuevotesorero"),
    url(r'^editartesorero/(?P<slug>.*)/(?P<pk>.*)/$', Editartesorero.as_view(), name="urleditartesorero"),

    # operador

    url(r'^poperador/$', Poperador.as_view(), name="urlpoperador"),
    url(r'^buscaroperador/$', buscarusuariosop.as_view(), name="urlbuscarusuriooperador"),
    url(r'^listaoperador/(?P<doc>.*)/$', listaoperador.as_view(), name="urllistaoperador"),
    url(r'^nuevooperador/(?P<slug>.*)/$', Nuevooperador.as_view(), name="urlnuevooperador"),
    url(r'^editaroperador/(?P<slug>.*)/(?P<pk>.*)/$', Editarperador.as_view(), name="urleditaroperador"),
    #informacion acopio
    url(r'^informacionacopio/(?P<idaco>.*)/$', Informaionacopio.as_view(), name="urlinformacionacopio"),

]