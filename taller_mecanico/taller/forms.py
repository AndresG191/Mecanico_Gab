from django import forms
from .models import Auto, Servicio

class AutoForm(forms.ModelForm):
    class Meta:
        model = Auto
        fields = ['propietario', 'telefono', 'marca', 'modelo', 'placa', 'año', 'color']
        widgets = {
                'propietario': forms.TextInput(attrs={'placeholder': 'Nombre del cliente'}),
                'telefono': forms.TextInput(attrs={'placeholder': 'Ej. 833-123-4567'}),
                'marca': forms.TextInput(attrs={'placeholder': 'Ej. Toyota'}),
                'modelo': forms.TextInput(attrs={'placeholder': 'Ej. Corolla'}),
                'placa': forms.TextInput(attrs={'placeholder': 'Ej. ABC-1234'}),
                'observaciones': forms.Textarea(attrs={'placeholder': 'Observaciones adicionales', 'rows': 3}),
                'año': forms.TextInput(attrs={'placeholder': 'Ej. 2019'}),
                'color': forms.TextInput(attrs={'placeholder': 'Ej. Blanco'})
                
    }

class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ['costo', 'descripcion', 'estado', 'kilometraje']
        widgets = {
            'costo': forms.NumberInput(attrs={'placeholder': 'Costo del servicio'}),
            'descripcion': forms.Textarea(attrs={'placeholder': 'Descripción del servicio', 'rows': 3}),
            'kilometraje': forms.NumberInput(attrs={'placeholder': 'Ej. 45000'}),

        }
