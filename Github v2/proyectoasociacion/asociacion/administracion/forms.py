from django import forms
from .models import Asociacion, Presidente,Suplente_operador,Vereda,Acopio,Tesorera,Secretaria,Operador


class AsociacionForm(forms.ModelForm):
    class Meta:
        model = Asociacion
        fields = (
            'municipio_id',
            'codigo',
            'nombre',
            'nit',
            'direccion',

        )
        widgets = {
            'municipio_id': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'codigo': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el código',
                    'required': 'required'
                }),

            'nombre': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el Nombre',
                    'required': 'required'
                }),
            'nit': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el Nit',
                    'required': 'required'
                }),
            'direccion': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa la Dirección',
                    'required': 'required'
                })
        }


class PresidenteForm(forms.ModelForm):
    class Meta:
        model = Presidente
        fields = (
            'asociacion',
            'estadoactivo',
            'ano',

        )
        widgets = {
            'asociacion': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'ano': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                })

        }


class VeredaForm(forms.ModelForm):
    class Meta:
        model = Vereda
        fields = (
            'municipio_id',
            'codigovereda',
            'nombrevereda',

        )
        widgets = {
            'municipio_id': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'codigovereda': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el código de la vereda',
                    'required': 'required'
                }),
            'nombrevereda': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Ingresa el nombre de la vereda',
                    'required': 'required'
                })

        }


class AcopioForm(forms.ModelForm):
    class Meta:
        model = Acopio
        fields = (
            'codigo',
            'asociacion',
            'vereda',
            'nombreacopio',
            'descripcion',

        )
        widgets = {
            'codigo': forms.TextInput(
                attrs={

                    'class': "form-control",
                    'placeholder': 'Ingresa el código del Acopio',
                    'required': 'required'
                }),
            'asociacion': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'vereda': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'nombreacopio': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'placeholder': 'Ingresa el nombre del Acopio',
                    'required': 'required'
                }),
            'descripcion': forms.Textarea(
                attrs={
                    'class': "form-control",
                    'placeholder': 'Descripcion',
                    'required': 'required'
                })

        }


class SecretariaForm(forms.ModelForm):
    class Meta:
        model = Secretaria
        fields = (
            'acopio',
            'estadoactivo',
            'ano',

        )
        widgets = {
            'usuario': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'acopio': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),

            'ano': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                })

        }


class OperadorForm(forms.ModelForm):
    class Meta:
        model = Operador
        fields = (
            'acopio',
            'estadoactivo',
            'ano',

        )
        widgets = {

            'acopio': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),

            'ano': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                })

        }


class SuplenteForm(forms.ModelForm):
    class Meta:
        model = Suplente_operador
        fields = (
            'usuario',
            'acopio',
            'estadoactivo',
            'ano',

        )
        widgets = {
            'usuario': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'acopio': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),

            'ano': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                })

        }


class TesoreraForm(forms.ModelForm):
    class Meta:
        model = Tesorera
        fields = (
            'acopio',
            'estadoactivo',
            'ano',

        )
        widgets = {
            'usuario': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'acopio': forms.Select(
                attrs={
                    'class': "custom-select",

                }),

            'ano': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required'
                })

        }


