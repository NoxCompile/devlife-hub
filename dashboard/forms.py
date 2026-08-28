from django import forms
from .models import SesionEstudio

class SesionEstudioForm(forms.ModelForm):
    class Meta:
        model = SesionEstudio
        fields = ['ramo', 'fecha', 'duracion_horas', 'tema_tratado', 'notas']
        widgets = {
            'ramo': forms.Select(attrs={
                'class': 'w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-indigo-500'
            }),
            'fecha': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-indigo-500'
            }),
            'duracion_horas': forms.NumberInput(attrs={
                'step': '0.25',
                'placeholder': 'Ej: 1.5',
                'class': 'w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-indigo-500'
            }),
            'tema_tratado': forms.TextInput(attrs={
                'placeholder': 'Ej: Modelos ORM y Migraciones',
                'class': 'w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-indigo-500'
            }),
            'notas': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Dudas o puntos clave a repasar...',
                'class': 'w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-sm text-white focus:outline-none focus:border-indigo-500'
            }),
        }