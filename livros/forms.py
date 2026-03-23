from django import forms
from .models import Livro


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            "titulo",
            "autor",
            "descricao",
            "data_publicacao",
            "categoria",
            "estoque",
        ]

        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control"
            }),
            "autor": forms.Select(attrs={
                "class": "form-select"
            }),
            "descricao": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),
            "data_publicacao": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "categoria": forms.Select(attrs={
                "class": "form-select"
            }),
        }