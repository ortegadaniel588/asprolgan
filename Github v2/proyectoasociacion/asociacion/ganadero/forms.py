from django import forms
from .models import Ganadero, Registroleche, Entregaleche, Pagosleche,Ganaderoruv


class GanaderoForm(forms.ModelForm):
    class Meta:
        model = Ganadero
        fields = (
            'estado',
            'estadoasociado',
            'acopio',

        )
        widgets = {
            'estado': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
            'estadoasociado': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required'
                }),
        }


class RegistrolecheForm(forms.ModelForm):
    class Meta:
        model = Registroleche
        fields = (
            'cantidad',
            'pruebaalchol',
            'pruebamastitis',
            'pruebareductasa',
            'fechaentrega',

        )
        widgets = {        
            'cantidad': forms.NumberInput(
                attrs={

                    'class': "form-control",
                    'required': 'required',

                }),
            'pruebaalchol': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required',
                }),
            'pruebamastitis': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required',
                }),
            'fechaentrega': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required',

                }),
        }

    def __init__(self, *args, **kwargs):
        super(RegistrolecheForm, self).__init__(*args, **kwargs)
        if self.instance.fechaentrega is None:
            self.fields['fechaentrega'].disabled = True
        else:
            self.fields['fechaentrega'].disabled = True


class EditarlecheForm(forms.ModelForm):
    class Meta:
        model = Registroleche
        fields = (
            'cantidad',
            'pruebaalchol',
            'pruebamastitis',
            'pruebareductasa',
            'fechaentrega',
            'resulreductasa',

        )
        widgets = {
            'cantidad': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',
                }),
            'pruebaalchol': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required',
                }),
            'pruebamastitis': forms.Select(
                attrs={
                    'class': "custom-select",
                    'required': 'required',
                }),
            'fechaentrega': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required',

                }),
            'resulreductasa': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',
                }),
        }

    def __init__(self, *args, **kwargs):
        super(EditarlecheForm, self).__init__(*args, **kwargs)
        if self.instance.fechaentrega is None:
            self.fields['cantidad'].disabled = True
        else:
            self.fields['cantidad'].disabled = True

        if self.instance.fechaentrega is None:
            self.fields['pruebaalchol'].disabled = True
        else:
            self.fields['pruebaalchol'].disabled = True

        if self.instance.fechaentrega is None:
            self.fields['pruebamastitis'].disabled = True
        else:
            self.fields['pruebamastitis'].disabled = True

        if self.instance.fechaentrega is None:
            self.fields['pruebareductasa'].disabled = True
        else:
            self.fields['pruebareductasa'].disabled = True

        if self.instance.fechaentrega is None:
            self.fields['fechaentrega'].disabled = True
        else:
            self.fields['fechaentrega'].disabled = True


class EntregalecheForm(forms.ModelForm):
    class Meta:
        model = Entregaleche
        fields = (
            'fechaentrega',
            'medidaregla',
            'cantidad',
            'nombreconductor',
            'documento',
            'telefono',
            'placavehiculo',

        )
        widgets = {
            'fechaentrega': forms.DateInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',
                }),
            'medidaregla': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',
                }),
            'cantidad': forms.NumberInput(
                attrs={

                    'class': "form-control",
                    'required': 'required',

                }),
            'nombreconductor': forms.TextInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',
                }),

            'documento': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',

                }),
            'telefono': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'required': 'required',

                }),
            'placavehiculo': forms.TextInput(
                attrs={
                    'onkeyup': 'javascript:this.value=this.value.toUpperCase();',
                    'class': "form-control",
                    'required': 'required',
                })
        }

    def __init__(self, *args, **kwargs):
        super(EntregalecheForm, self).__init__(*args, **kwargs)
        if self.instance.fechaentrega is None:
            self.fields['fechaentrega'].disabled = True
        else:
            self.fields['fechaentrega'].disabled = True


class PagoslecheForm(forms.ModelForm):
    class Meta:
        model = Pagosleche
        fields = (
            'valorlitro',
            'descuento',
            'descripcion',

        )
        widgets = {
            'valorlitro': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),
            'descuento': forms.NumberInput(
                attrs={
                    'class': "form-control",
                    'required': 'required'
                }),

            'descripcion': forms.Textarea(
                attrs={
                    'class': "form-control",
                    'rows': 2
                }),
        }


class GanaderoruvForm(forms.ModelForm):
    class Meta:
        model = Ganaderoruv
        fields = (
            'certificado',
        )
        widgets = {
        }

class GanaderoruvFormeditar(forms.ModelForm):
    class Meta:
        model = Ganaderoruv
        fields = (
            'fecharuv',
            'validar'
        )
        widgets = {
            'fecharuv': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': "form-control",
                    'required': 'required',
                }),
        }