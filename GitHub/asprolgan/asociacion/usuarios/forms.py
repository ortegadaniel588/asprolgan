from django import forms
from .models import Usuarioas

class Ingresousuario(forms.Form):

    username = forms.CharField(widget=forms.TextInput(
                                   attrs={
                                       'class': "form-control text-center",
                                       'placeholder': 'Usuario',
                                       'autofocus': 'autofocus',
                                       'required': 'required'
                                   }
                               )
                               )
    password = forms.CharField(
                               widget=forms.PasswordInput(
                                   attrs={
                                       'class': "form-control text-center",
                                       'placeholder': 'Contraseña',
                                       'required': 'required'}
                               )
                               )


class UsuariosasForm(forms.ModelForm):

    class Meta:

        model = Usuarioas
        fields = (
            'username',
            'email',
            'tipodocumento',
            'documento',
            'apellido1',
            'apellido2',
            'nombre1',
            'nombre2',
            'genero',
            'fechanacimieto',
            'estadocivil',
            'direccion',
            'municipio',
            'telefono',
            'celular',

        )
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'autofocus': 'autofocus',
                    'placeholder': 'Ingresa tu correo electrónico',
                    'required': 'required'
                }),
            'email': forms.EmailInput(
                attrs={
                    'type': 'email',
                    'class': "form-control",
                    'placeholder': 'Confirma tu correo electrónico',
                    'required': 'required'
                }),
            'tipodocumento': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
            'documento': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa tu documento de identificación',
                    'required': 'required'
                }),
            'expedidoen': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Expedido en',
                }),
            'apellido1': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Primer apellido',
                    'required': 'required'
                }),
            'apellido2': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Segundo apellido',
                }),
            'nombre1': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Primer nombre',
                    'required': 'required'
                }),
            'nombre2': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Segundo nombre',
                }),
            'genero': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
            'fechanacimieto': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                }),
            'estadocivil': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
            'direccion': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa tu dirección',
                    'required': 'required'
                }),
            'municipio': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),

            'telefono': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Teléfono',
                }),
            'celular': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Celular/Movil',
                })


        }