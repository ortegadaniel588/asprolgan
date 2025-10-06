from django import forms
from .models import Usuarioas,Codigofamilia,Familia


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
            'email': forms.EmailInput(
                attrs={
                    'type': 'email',
                    'class': "form-control",
                    'placeholder': 'Ingresa el correo electrónico',

                }),
            'tipodocumento': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'documento': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el número de documento',
                    'required': 'required'
                }),
            'expedidoen': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Expedido en',
                }),
            'apellido1': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Ingresa el primer apellido',
                    'required': 'required'
                }),
            'apellido2': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Ingresa el segundo apellido',
                }),
            'nombre1': forms.TextInput(
                attrs={
                    'id': 'nombre1',
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Ingresa el primer nombre',
                    'required': 'required'
                }),
            'nombre2': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Ingresa el segundo nombre',
                    #'style': 'text-transform:uppercase',
                }),
            'genero': forms.Select(
                attrs={
                    'class': "custom-select",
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
                    'class': "custom-select",
                    'required': 'required'
                }),
            'direccion': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa la dirección',
                    'required': 'required'
                }),
            'municipio': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),

            'telefono': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el número del móvil 1',
                }),
            'celular': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el número del móvil 2',
                })

        }


class CodigofamiliaForm(forms.ModelForm):
    class Meta:
        model = Codigofamilia
        fields = (

        )
        widgets = {


        }


class FamiliaForm(forms.ModelForm):
    class Meta:
        model = Familia
        fields = (
            'jefehogar',
        )
        widgets = {

        }
