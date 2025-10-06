from django.conf.urls import url
# from . import views
from .views import Vistapublica,Vistaprincipal,Accesodenegado

urlpatterns = [
    # URL HOMEPAGE
    url(r'^$', Vistapublica.as_view(), name="index"),
    url(r'^vistaprincipal/$', Vistaprincipal.as_view(), name="urlvistaprincipal"),
    url(r'^accesodenegado/$', Accesodenegado.as_view(), name="urlaccesodenegado"),

]
