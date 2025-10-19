from django import forms
from .models import Venda


class VendaForm(forms.ModelForm):
    class Meta:
        model = Venda
        fields = ['numero_ficha', 'nome_comprador', 'nome_vendedor', 'status', 'observacao']
        widgets = {
            'numero_ficha': forms.NumberInput(attrs={'class': 'form-control'}),
            'nome_comprador': forms.TextInput(attrs={'class': 'form-control'}),
            'nome_vendedor': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.TextInput(attrs={'class': 'form-control'}),
            'observacao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class ConsultaForm(forms.Form):
    numero_ficha = forms.IntegerField(
        required=False, 
        label="Número da Ficha",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Digite o número da ficha'})
    )
    nome_comprador = forms.CharField(
        required=False, 
        max_length=200, 
        label="Nome do Comprador",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o nome do comprador'})
    )
    nome_vendedor = forms.CharField(
        required=False, 
        max_length=200, 
        label="Nome do Vendedor",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite o nome do vendedor'})
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos'), ('retirado', 'Retirado'), ('pendente', 'Pendente')],
        label="Status",
        widget=forms.Select(attrs={'class': 'form-control'})
    )


class ImportarExcelForm(forms.Form):
    arquivo_excel = forms.FileField(
        label="Arquivo Excel (.xlsx)",
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': '.xlsx'})
    )
    sobrescrever = forms.BooleanField(
        required=False,
        initial=False,
        label="Sobrescrever dados existentes",
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
