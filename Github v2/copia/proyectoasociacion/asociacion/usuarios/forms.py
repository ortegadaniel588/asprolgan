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
            'username': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'autofocus': 'autofocus',
                    'placeholder': 'Ingresa tu usuario',
                    'required': 'required'
                }),
            'email': forms.EmailInput(
                attrs={
                    'type': 'email',
                    'class': "form-control",
                    'placeholder': 'Escribe tu correo electronico',

                }),
            'tipodocumento': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
            'documento': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa  documento',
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
                    'placeholder': 'Primer apellido',
                    'required': 'required'
                }),
            'apellido2': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Segundo apellido',
                }),
            'nombre1': forms.TextInput(
                attrs={
                    'id': 'nombre1',
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Primer nombre',
                    'required': 'required'
                }),
            'nombre2': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Segundo nombre',
                    'style': 'text-transform:uppercase',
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

            'telefono': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Teléfono',
                }),
            'celular': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Celular/Movil',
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
            'parentesco',
            'jefehogar',
        )
        widgets = {
            'parentesco': forms.Select(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
        }
